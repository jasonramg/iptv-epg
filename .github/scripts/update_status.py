from __future__ import annotations

import gzip
import json
import os
import re
import subprocess
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

REPO_EPG_DIR = Path("epg")
STATE_REPO = os.environ.get("GITHUB_REPOSITORY", "jasonramg/iptv-epg")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
XMLTV_TIME_FORMATS = ("%Y%m%d%H%M%S %z", "%Y%m%d%H%M%S")

PROVIDER_NAMES = {
    "airtel": "Airtel",
    "dishtv": "Dish TV",
    "jiotv": "JioTV",
    "plextv": "Plex TV",
    "runntv": "RunNTV",
    "slingtv": "Sling TV",
    "sundirectgo": "SunDirect GO",
    "sunnxt": "Sun NXT",
    "swifttv": "Swift TV",
    "tataplay": "Tata Play",
    "tataplaysmart": "TataPlay Smart",
    "vzy": "VZY",
    "yupptv": "YuppTV",
    "zee5": "ZEE5",
}


def parse_xmltv_time(value: str | None) -> datetime | None:
    if not value:
        return None
    value = value.strip()
    for fmt in XMLTV_TIME_FORMATS:
        try:
            parsed = datetime.strptime(value, fmt)
        except ValueError:
            continue
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed
    return None


def epg_coverage_days(gz_path: Path) -> int | None:
    """Estimate guide length from coverage window, rounded to nearest day.

    Using the earliest programme start and latest programme stop avoids
    counting a single programme that crosses midnight (or starts before the
    main guide window) as an extra calendar day.
    """
    earliest = None
    latest = None
    try:
        with gzip.open(gz_path, "rb") as stream:
            for _, elem in ET.iterparse(stream, events=("end",)):
                if elem.tag == "programme":
                    start = parse_xmltv_time(elem.attrib.get("start"))
                    stop = parse_xmltv_time(elem.attrib.get("stop"))
                    if start is not None and stop is not None and stop > start:
                        if earliest is None or start < earliest:
                            earliest = start
                        if latest is None or stop > latest:
                            latest = stop
                elem.clear()
    except (OSError, EOFError, ET.ParseError):
        return None
    if earliest is None or latest is None or latest <= earliest:
        return None
    days = (latest - earliest).total_seconds() / 86400
    return max(1, int(days + 0.5))


def api_last_commit(path: str) -> datetime | None:
    url = (
        f"https://api.github.com/repos/{STATE_REPO}/commits"
        f"?path=epg/{path}&sha=main&per_page=1"
    )
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "epg-status-updater",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            data = json.loads(response.read().decode("utf-8"))
        if not data:
            return None
        stamp = data[0]["commit"]["committer"]["date"]
        return datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    except (OSError, ValueError, KeyError, TypeError, IndexError, urllib.error.HTTPError):
        return None


def git_last_commit(path: str) -> datetime | None:
    try:
        ts = subprocess.check_output(
            [
                "git",
                "log",
                "-1",
                "--format=%ct",
                "--",
                f"epg/{path}",
            ],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
        if not ts:
            return None
        return datetime.fromtimestamp(int(ts), tz=timezone.utc)
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def format_age(commit_time: datetime, now: datetime) -> str:
    seconds = max(0, int((now - commit_time).total_seconds()))
    if seconds < 60:
        return "just now"
    if seconds < 3600:
        return f"{seconds // 60}m ago"
    if seconds < 86400:
        return f"{seconds // 3600}h ago"
    return f"{seconds // 86400}d ago"


def format_size(size_bytes: int) -> str:
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.0f} KB"
    return f"{size_bytes / (1024 * 1024):.1f} MB"


def main() -> None:
    now = datetime.now(timezone.utc)
    rows = []

    for index, file in enumerate(sorted(REPO_EPG_DIR.glob("*.xml.gz")), start=1):
        provider = file.stem.replace(".xml", "")
        commit_time = api_last_commit(file.name) or git_last_commit(file.name)
        if commit_time is None:
            updated = "Unknown"
            status = "🔴 Stale"
        else:
            updated = format_age(commit_time, now)
            age_seconds = max(0, (now - commit_time).total_seconds())
            status = "🟢 Fresh" if age_seconds < 24 * 3600 else "🔴 Stale"

        size = format_size(file.stat().st_size)
        days = epg_coverage_days(file)
        days_label = (
            f"{days} day" if days == 1 else f"{days} days" if days else "—"
        )
        xml_url = (
            f"https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/{provider}.xml"
        )
        gz_url = (
            f"https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/{provider}.xml.gz"
        )
        display = PROVIDER_NAMES.get(provider, provider.title())
        rows.append(
            f"| {index} | **{display}** | {days_label} | {updated} | {size} | {status} | "
            f"[XML]({xml_url}) · [GZ]({gz_url}) |"
        )

    table = [
        "| Sr. No. | Provider | EPG Days | Last Updated | Size (GZ) | Status | Download |",
        "|--------:|:---------|---------:|:-------------|-----------:|:------:|:---------|",
        *rows,
        "",
        f"_Status last checked: {now.strftime('%d %b %Y, %H:%M UTC')}_",
    ]
    table_text = "\n".join(table)

    readme = Path("README.md")
    content = readme.read_text(encoding="utf-8")
    content = re.sub(
        r"<!-- EPG_STATUS_START -->.*?<!-- EPG_STATUS_END -->",
        f"<!-- EPG_STATUS_START -->\n{table_text}\n<!-- EPG_STATUS_END -->",
        content,
        flags=re.S,
    )
    readme.write_text(content, encoding="utf-8", newline="\n")
    print("README status table updated.")


if __name__ == "__main__":
    main()
