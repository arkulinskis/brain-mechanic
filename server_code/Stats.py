"""The old anonymous tally of how often each check was run. Nothing is added to it any more (see count_scan);
admins can still read the old numbers."""
import anvil.server
from anvil.tables import app_tables

from . import common as C
from . import DemoData


def _month():
    return C.now().strftime("%Y-%m")


@anvil.server.callable
def count_scan(scan_id):
    """Counts nothing any more: the app stores nothing about a check unless the person asks (2026-12-26).
    Kept so a browser with the older page open doesn't get an error."""
    return C.ok(counted=False)


def tallies(month=None):
    out = {}
    for r in app_tables.scan_counts.search():
        if month and r["month"] != month:
            continue
        out[r["scan_id"]] = out.get(r["scan_id"], 0) + (r["n"] or 0)
    return out


@anvil.server.callable
def shop_stats():
    """Public: the most-run checks this month (demo tallies included until an admin removes demo data)."""
    DemoData.ensure_loaded()
    month = tallies(_month())
    top = sorted(month.items(), key=lambda kv: -kv[1])[:6]
    return {"top": [{"scan_id": k, "n": v} for k, v in top], "month_total": sum(month.values()),
            "all_time": sum(tallies().values())}
