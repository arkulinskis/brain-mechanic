from anvil import *

from ._anvil_designer import ToolTemplate
from ... import bm, state


class Tool(ToolTemplate):
    """#toolbox/<id>: one tool. The live widget (bm-engine.js) or worksheet (Components.Worksheet) comes first; the steps
    are open when there is none. Why it works and what it is used for are folded."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        t = bm.one("tools", list(args)[0])
        self.page_title = t["n"]
        adhd = t.get("cat") == "adhd"
        state.set_attr(self.back_link, "href", "#adhd" if adhd else "#toolbox")
        self.back_text.text = "ADHD" if adhd else "Toolbox"
        self.title.text = t["n"]
        state.heading(self.title, 1)
        self.line.text = t.get("line", "")
        w = t.get("w") or ""
        self.widget.visible = bool(w) and w not in ("sheet", "garage")
        if self.widget.visible:
            self.widget.tool_id = t["id"]
        self.sheet.visible = w == "sheet"
        if w == "sheet":
            self.sheet.tool_id = t["id"]
        self.garage_box.visible = w == "garage"
        self.widget_box.visible = bool(w)
        used = bm.rows("conditions", [c["id"] for c in bm.items("conditions") if t["id"] in (c.get("tools") or [])])
        used += bm.rows("patterns", [p["id"] for p in bm.items("patterns") if t["id"] in (p.get("tools") or [])])
        folds = [{"h": "How to do it", "ul": t.get("steps"), "open": not w}, {"h": "Why it works", "ps": [t.get("why", "")]}]
        if used:
            folds.append({"h": "What people use it for", "rows": used})
        self.folds_panel.items = folds
        self.plan_button.visible = bool(state.me())
        self.plan_button.plan_kind, self.plan_button.plan_ref = "tool", t["id"]
        self.foot.show("toolbox/" + t["id"])
