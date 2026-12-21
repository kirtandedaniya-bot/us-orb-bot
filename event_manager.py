"""Tier-1 US macro blackout from a static official calendar.

Finnhub's economic-calendar endpoint is premium-only (403 on free keys), so dates are
hardcoded from bls.gov/schedule (CPI, Employment Situation) and federalreserve.gov (FOMC
decision day). Extend CALENDAR when BLS publishes the next year's schedule.
"""
from datetime import date, datetime
from typing import Optional
from zoneinfo import ZoneInfo

CALENDAR = {
    # 2026 remaining (source: BLS 2026 schedule, FOMC 2026 calendar)
    "2026-12-04": "Nonfarm Payrolls (Nov)",
    "2026-12-09": "FOMC rate decision",
    "2026-12-10": "CPI (Nov)",
    # 2027 (sources: BLS 2027 CPI + Employment Situation schedules; Fed 2027 FOMC calendar,
    # decision day = 2nd day; FOMC dates tentative until confirmed at the prior meeting)
    "2027-01-08": "Nonfarm Payrolls (Dec)",
    "2027-01-13": "CPI (Dec)",
    "2027-01-27": "FOMC rate decision",
    "2027-02-05": "Nonfarm Payrolls (Jan)",
    "2027-02-11": "CPI (Jan)",
    "2027-03-05": "Nonfarm Payrolls (Feb)",
    "2027-03-10": "CPI (Feb)",
    "2027-03-17": "FOMC rate decision",
    "2027-04-02": "Nonfarm Payrolls (Mar)",
    "2027-04-13": "CPI (Mar)",
    "2027-04-28": "FOMC rate decision",
    "2027-05-07": "Nonfarm Payrolls (Apr)",
    "2027-05-12": "CPI (Apr)",
    "2027-06-04": "Nonfarm Payrolls (May)",
    "2027-06-09": "FOMC rate decision",
    "2027-06-10": "CPI (May)",
    "2027-07-02": "Nonfarm Payrolls (Jun)",
    "2027-07-14": "CPI (Jun)",
    "2027-07-28": "FOMC rate decision",
    "2027-08-06": "Nonfarm Payrolls (Jul)",
    "2027-08-11": "CPI (Jul)",
    "2027-09-03": "Nonfarm Payrolls (Aug)",
    "2027-09-14": "CPI (Aug)",
    "2027-09-15": "FOMC rate decision",
    "2027-10-08": "Nonfarm Payrolls (Sep)",
    "2027-10-14": "CPI (Sep)",
    "2027-10-27": "FOMC rate decision",
    "2027-11-05": "Nonfarm Payrolls (Oct)",
    "2027-11-10": "CPI (Oct)",
    "2027-11-17": "FOMC rate decision",
    "2027-12-03": "Nonfarm Payrolls (Nov)",
    "2027-12-10": "CPI (Nov)",
}
LAST_COVERED = date(2027, 12, 31)  # CPI/NFP coverage ends here; add 2028 when BLS posts it


def is_macro_blackout_active(market: str = "US") -> Optional[str]:
    """Event name if today (New York) is a tier-1 day, else None. Raises when coverage expired."""
    today = datetime.now(ZoneInfo("America/New_York")).date()
    if today > LAST_COVERED:
        raise RuntimeError("macro calendar out of date — add CPI/NFP dates to event_manager.CALENDAR")
    return CALENDAR.get(today.isoformat())
