#!/usr/bin/env python3
"""Zero-dependency CLI for NDPA 2023 & GAID 2025 checklist, CAR deadlines, and 72h WAT breach window."""

from __future__ import annotations

import argparse
import calendar
import json
import pathlib
import sys
from datetime import date, datetime, timedelta, timezone

WAT = timezone(timedelta(hours=1), name="WAT")
NDPA_ASSENT_DATE = date(2023, 6, 12)


def _resolve_data_dir() -> pathlib.Path:
    local_dir = pathlib.Path(__file__).resolve().parent / "data"
    if local_dir.is_dir():
        return local_dir
    installed_dir = pathlib.Path(sys.prefix) / "share" / "ndpa-gaid-2025-checklist" / "data"
    if installed_dir.is_dir():
        return installed_dir
    return local_dir


DATA_DIR = _resolve_data_dir()


def load_checklist() -> dict:
    return json.loads((DATA_DIR / "gaid-2025-schedule2-checklist.json").read_text(encoding="utf-8"))


def load_reference() -> dict:
    return json.loads((DATA_DIR / "ndpa-2023-reference.json").read_text(encoding="utf-8"))


def calculate_breach_deadline(date_str: str, time_str: str, now_utc: datetime | None = None) -> dict:
    aware_naive = datetime.strptime(f"{date_str.strip()} {time_str.strip()}", "%Y-%m-%d %H:%M")
    aware_wat = aware_naive.replace(tzinfo=WAT)
    deadline_wat = aware_wat + timedelta(hours=72)
    ref_now = (now_utc or datetime.now(timezone.utc)).astimezone(WAT)
    hours_remaining = round((deadline_wat - ref_now).total_seconds() / 3600.0, 1)
    is_elapsed = deadline_wat <= ref_now
    if is_elapsed:
        urgency = "The 72-hour window has passed: document reasons for delay immediately."
    elif hours_remaining <= 24:
        urgency = "Less than 24 hours left: prioritise NDPC notice preparation."
    else:
        urgency = "Within the 72-hour statutory window."
    return {
        "statutoryBasis": "NDPA 2023 Section 40",
        "awareWat": aware_wat.strftime("%a, %d %b %Y at %H:%M WAT"),
        "deadlineWat": deadline_wat.strftime("%a, %d %b %Y at %H:%M WAT"),
        "hoursRemaining": hours_remaining,
        "isElapsed": is_elapsed,
        "urgency": urgency,
        "onlineCalculator": "https://estreat.ng/tools/breach-clock/",
    }


def add_months(d: date, months: int) -> date:
    total_months = (d.year * 12 + (d.month - 1)) + months
    year, month_zero = divmod(total_months, 12)
    month = month_zero + 1
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, min(d.day, last_day))


def evaluate_car_deadline(incorporated_str: str, tier: str, as_of: date | None = None) -> dict:
    inc = date.fromisoformat(incorporated_str.strip())
    tier_norm = tier.strip().upper()
    today = as_of or date.today()

    if tier_norm == "OHL":
        return {
            "tier": "OHL",
            "requiresCarFiling": False,
            "rule": "GAID 2025 Article 10: Ordinary-High Level (OHL) entities renew NDPC registration annually rather than filing a full Compliance Audit Return.",
            "confirmWithDpco": True,
            "guideUrl": "https://estreat.ng/guides/data-controller-of-major-importance/",
        }

    if inc < NDPA_ASSENT_DATE:
        next_march31 = date(today.year if (today.month, today.day) <= (3, 31) else today.year + 1, 3, 31)
        handoff = next_march31 - timedelta(days=42)
        return {
            "tier": tier_norm,
            "incorporated": inc.isoformat(),
            "requiresCarFiling": True,
            "statutoryArticle": "GAID 2025 Article 10(7)",
            "nextCarDeadline": next_march31.isoformat(),
            "recommendedDpcoHandoffDate": handoff.isoformat(),
            "latePenalty": "50% of the stipulated CAR filing fee plus the filing fee (GAID 2025 Article 10(9)).",
            "guideUrl": "https://estreat.ng/guides/ndpc-car-checklist-2027/",
        }

    first_car_due = add_months(inc, 15)
    if today <= first_car_due:
        target = first_car_due
        article = "GAID 2025 Article 10(8) (First CAR within 15 months of establishment)"
    else:
        target = date(today.year if (today.month, today.day) <= (3, 31) else today.year + 1, 3, 31)
        article = "GAID 2025 Article 10(8) -> subsequent annual 31 March cycle"
    handoff = target - timedelta(days=42)
    return {
        "tier": tier_norm,
        "incorporated": inc.isoformat(),
        "requiresCarFiling": True,
        "statutoryArticle": article,
        "nextCarDeadline": target.isoformat(),
        "recommendedDpcoHandoffDate": handoff.isoformat(),
        "latePenalty": "50% of the stipulated CAR filing fee plus the filing fee (GAID 2025 Article 10(9)).",
        "guideUrl": "https://estreat.ng/guides/ndpc-car-checklist-2027/",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="NDPA 2023 & GAID 2025 Reference CLI (Estreat Solutions Limited)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_breach = sub.add_parser("breach", help="Calculate 72-hour NDPA s.40 breach notification window in WAT")
    p_breach.add_argument("date", help="Awareness date in WAT (YYYY-MM-DD)")
    p_breach.add_argument("time", help="Awareness time in WAT (HH:MM, 24h)")

    p_car = sub.add_parser("car-deadline", help="Check GAID 2025 CAR filing rule and deadline")
    p_car.add_argument("--incorporated", required=True, help="Entity incorporation date (YYYY-MM-DD)")
    p_car.add_argument("--tier", default="EHL", choices=["UHL", "EHL", "OHL"], help="NDPC DCPMI tier")

    p_list = sub.add_parser("list", help="List Schedule 2 CAR preparation domains")
    p_list.add_argument("--domain", default=None, help="Filter by domain id (e.g. governance, ropa, breach, dpco)")

    args = parser.parse_args(argv)
    if args.cmd == "breach":
        print(json.dumps(calculate_breach_deadline(args.date, args.time), indent=2))
    elif args.cmd == "car-deadline":
        print(json.dumps(evaluate_car_deadline(args.incorporated, args.tier), indent=2))
    elif args.cmd == "list":
        data = load_checklist()["domains"]
        if args.domain:
            data = [d for d in data if d["id"] == args.domain.lower()]
        print(json.dumps(data, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
