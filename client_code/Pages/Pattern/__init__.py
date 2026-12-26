from anvil import *

from ._anvil_designer import PatternTemplate
from ... import bm, state


class Pattern(PatternTemplate):
    """#factory/<id>: one upbringing pattern: the inner voice and what it looked like; what it can install, how people
    rewire it, tools, where it shows up and the research are folded."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        p = bm.one("patterns", list(args)[0])
        self.page_title = p["n"]
        self.title.text = p["n"]
        state.heading(self.title, 1)
        self.voice.text = "“%s”" % str(p.get("voice", "")).strip("“”")
        self.looked_panel.items = bm.lis(p.get("looked"))
        aka = ", ".join(p.get("aka") or [])
        folds = [{"h": "What it can install", "ul": p.get("installs")},
                 {"h": "Rewiring it", "ul": p.get("rewire"), "rows": bm.rows("tools", p.get("tools"))},
                 {"h": "Where it can show up", "rows": bm.rows("conditions", p.get("conds"))},
                 {"h": "The research", "ps": [x for x in (p.get("note"), "Also called: %s." % aka if aka else "") if x]}]
        self.folds_panel.items = [f for f in folds if f.get("ul") or f.get("rows") or f.get("ps")]
        self.plan_button.visible = bool(state.me())
        self.plan_button.plan_kind, self.plan_button.plan_ref = "pattern", p["id"]
        self.foot.show("factory/" + p["id"])
