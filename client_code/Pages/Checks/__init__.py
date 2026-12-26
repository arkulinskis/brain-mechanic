from anvil import *

from ._anvil_designer import ChecksTemplate
from ... import bm


class Checks(ChecksTemplate):
    """#diagnose/scans: the published screeners first, our own checks folded, and what this browser still holds."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        scans = bm.items("scans")
        self.main_panel.items = bm.rows("scans", [s["id"] for s in scans if s.get("kind") == "validated"])
        self.folds_panel.items = [
            {"h": "Our own checks", "ps": ["Written in plain words from the diagnostic criteria. Good for thinking, not validated tests."],
             "rows": bm.rows("scans", [s["id"] for s in scans if s.get("kind") == "pattern"])},
            {"h": "About your childhood", "rows": bm.rows("scans", [s["id"] for s in scans if s.get("kind") in ("aces", "factory")])}]
        b = bm.by_id("scans")
        mine = []
        for sid, runs in bm.by_scan(bm.merge_results(bm.local_results())).items():
            if sid in b:
                m = bm.mileage(runs)
                mine.append({"href": "#scan/" + sid, "title": b[sid]["n"], "sub": "%s, %s. %s" % (bm.score_text(m["last"]), bm.fmt_date(m["last"].get("taken")), bm.due_text(m))})
        self.mine_sec.visible = bool(mine)
        self.mine_panel.items = mine
