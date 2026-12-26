from anvil import *
import anvil.js
from anvil.js import window

from ._anvil_designer import ManualTemplate
from ... import bm, router, state

ALSO = [("tool", "tools", "Things to try", 5), ("scan", "scans", "Checks", 4), ("pattern", "patterns", "From your upbringing", 5)]
URGENT = ("suicidal", "selfharm", "abuse", "psychosis")


class Manual(ManualTemplate):
    """#manual (ten folded parts), #manual/sys/<system> (that part open), #manual/s/<words> (old links and shared
    lookups) and #manual/find: words typed here or on the landing page. What a person types is never put in the
    address, so it is not in the browser's history."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        args = list(args)
        mode = args[0] if args else ""
        self.sys = args[1] if mode == "sys" and len(args) > 1 else ""
        self.query = "/".join(args[1:]) if mode == "s" else bm.asked() if mode == "find" else ""
        state.set_control_attr(self.q_box, "aria-label", "Search the manual in your own words")
        state.set_control_attr(self.q_box, "type", "search")
        state.live(self.found)
        self.q_box.text = self.query
        self._timer = None
        self._draw()

    def after_open(self):
        window.scrollTo(0, 0)

    @handle("q_box", "change")
    def q_box_change(self, **event_args):
        if self._timer is not None:
            window.clearTimeout(self._timer)
        self._timer = window.setTimeout(anvil.js.report_exceptions(self._typed), 200)

    @handle("q_box", "pressed_enter")
    def q_box_pressed_enter(self, **event_args):
        self._typed()

    def _typed(self):
        self._timer = None
        self.query = (self.q_box.text or "").strip()
        bm.ask(self.query)
        router.replace("manual", "find") if self.query else router.replace("manual")
        self._draw()

    def help_click(self, event):
        bm.crisis()

    def _draw(self):
        v = self.query
        self.none_box.visible = self.urgent_box.visible = False
        self.rows_panel.items = []
        self.found.text = ""
        if not v:
            conds = bm.items("conditions")
            self.folds_panel.items = [{"h": s["name"], "n": s["part"], "open": s["id"] == self.sys,
                                       "rows": bm.rows("conditions", [c["id"] for c in conds if c["sys"] == s["id"]])
                                       + ([{"href": "#factory", "title": "Every upbringing pattern", "sub": ""}] if s["id"] == "factory" else [])}
                                      for s in bm.meta()["SYSTEMS"]]
            return
        res = bm.search(v)
        top = res[0]["score"] if res else 0
        good = [r for r in res if r["score"] >= top * 0.2]
        first = [r["id"] for r in good if r["type"] == "condition"]
        self.rows_panel.items = bm.rows("conditions", first[:4])
        self.urgent_box.visible = any(i in URGENT for i in first[:3])
        folds = [{"h": "More pages", "rows": bm.rows("conditions", first[4:9])}] if first[4:] else []
        for typ, kind, title, most in ALSO:
            ids = [r["id"] for r in good if r["type"] == typ][:most]
            if ids:
                folds.append({"h": title, "rows": bm.rows(kind, ids), "open": not first and not folds})
        self.folds_panel.items = folds
        self.none_box.visible = not (first or folds)
        self.found.text = "Nothing in the manual for those words yet." if self.none_box.visible else "Closest first."
