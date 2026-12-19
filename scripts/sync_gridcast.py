"""Sync live GridCast scoreboard metrics into Dash3210/README.md (stdlib only)."""

from __future__ import annotations

import argparse
import re
import urllib.request
from datetime import date
from pathlib import Path

SCOREBOARD_URL = "https://raw.githubusercontent.com/Dash3210/gridcast/main/docs/scoreboard.md"
START_MARKER = "<!-- gridcast-live-start -->"
END_MARKER = "<!-- gridcast-live-end -->"


def _extract_section(md: str, heading: str) -> str:
    pattern = rf"^## {re.escape(heading)}\s*$"
    match = re.search(pattern, md, flags=re.MULTILINE)
    if not match:
        raise ValueError(f"Section '## {heading}' not found in scoreboard.md")
    start = match.end()
    next_sec = re.search(r"^## ", md[start:], flags=re.MULTILINE)
    return md[start : start + next_sec.start()] if next_sec else md[start:]


def _extract_model_block(section: str, model: str) -> str:
    pattern = rf"^### {re.escape(model)}\s*$"
    match = re.search(pattern, section, flags=re.MULTILINE)
    if not match:
        raise ValueError(f"Model block '### {model}' not found")
    start = match.end()
    next_sub = re.search(r"^### ", section[start:], flags=re.MULTILINE)
    return section[start : start + next_sub.start()] if next_sub else section[start:]


def _field(block: str, label: str) -> str:
    match = re.search(rf"-\s+\*\*{re.escape(label)}:\*\*\s+(.+)", block)
    if not match:
        raise ValueError(f"Field '{label}' not found")
    return match.group(1).strip()


def build_live_bullet(scoreboard_md: str) -> str:
    all_settled = _extract_section(scoreboard_md, "Live Model Performance (All Settled Points)")
    snapshot = _extract_section(scoreboard_md, "Snapshot at Issue (Verified Vintage)")

    v3_all = _extract_model_block(all_settled, "lgbm-v3")
    pers_all = _extract_model_block(all_settled, "persistence-v0")
    v3_snap = _extract_model_block(snapshot, "lgbm-v3")

    pers_range = _field(pers_all, "Date range covered")
    start_str, end_str = [s.strip() for s in pers_range.split(" to ", 1)]
    days_live = (date.fromisoformat(end_str) - date.fromisoformat(start_str)).days + 1

    v3_mae = _field(v3_all, "Model MAE (macro mean, h=1..96)")
    v3_n = int(_field(v3_all, "Scored points"))
    pers_mae = _field(pers_all, "Model MAE (macro mean, h=1..96)")
    pers_n = int(_field(pers_all, "Scored points"))

    snap_v3_mae = _field(v3_snap, "Model MAE")
    snap_op_mae = _field(v3_snap, "Operator MAE (at issue)")
    snap_n = int(_field(v3_snap, "Scored points"))
    snap_skill_raw = float(_field(v3_snap, "Skill vs Operator").rstrip("%"))
    snap_skill = f"{snap_skill_raw:+.1f}%"

    return (
        f"- **{days_live} days live (`{start_str}` to `{end_str}`):** "
        f"`lgbm-v3` (3-hub wind/solar NWP + 3h generation mix) scores `{v3_mae}` gCO2/kWh "
        f"live macro MAE (`n={v3_n:,}` settled periods) vs. `{pers_mae}` (`n={pers_n:,}`) "
        f"for `persistence-v0` — and `{snap_v3_mae}` vs. `{snap_op_mae}` (`{snap_skill}` skill) "
        f"against verified at-issue NESO `/fw48h` snapshots (`n={snap_n:,}`). "
        "On the frozen 15-origin benchmark: `22.198` vs. `53.741` persistence "
        "(`75.0%` of the gap to `11.666` NESO closed). "
        "See the [live scoreboard](https://dash3210.github.io/gridcast/)."
    )


def update_readme(readme_path: Path, scoreboard_md: str) -> bool:
    content = readme_path.read_text(encoding="utf-8")
    if START_MARKER not in content or END_MARKER not in content:
        raise ValueError(f"Markers {START_MARKER} / {END_MARKER} missing in {readme_path}")
    bullet = build_live_bullet(scoreboard_md)
    replacement = f"{START_MARKER}\n{bullet}\n{END_MARKER}"
    updated = re.sub(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        replacement,
        content,
        count=1,
        flags=re.DOTALL,
    )
    if updated == content:
        return False
    readme_path.write_text(updated, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    parser.add_argument("--scoreboard", type=Path, default=None)
    parser.add_argument("--url", type=str, default=SCOREBOARD_URL)
    args = parser.parse_args()

    if args.scoreboard is not None:
        md = args.scoreboard.read_text(encoding="utf-8")
    else:
        req = urllib.request.Request(args.url, headers={"User-Agent": "Dash3210-profile-sync/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            md = resp.read().decode("utf-8")

    changed = update_readme(args.readme, md)
    print("README.md updated." if changed else "README.md already up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
