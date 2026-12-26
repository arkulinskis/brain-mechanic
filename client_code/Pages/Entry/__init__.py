from anvil import *

from ._anvil_designer import EntryTemplate
from ... import bm, content, state, trust

SHOWN = 4  # signs shown before the fold


class Entry(EntryTemplate):
    """#manual/<id>: one manual entry, one thought at a time: what it is, a few signs, one next step. Everything else is
    folded: when to see a professional, what to try, what is underneath, what professionals do, what it is mixed up with,
    where it can come from. Urgent entries start with Help now."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        c = bm.one("conditions", list(args)[0])
        m = bm.meta()
        st = m["STATUS"].get(c["st"]) or m["STATUS"]["concept"]
        self.page_title = c["n"]
        state.set_attr(self.back_link, "href", "#manual/sys/" + c["sys"])
        self.back_text.text = (m["systemById"].get(c["sys"]) or {}).get("name", "Manual")
        self.title.text = c["n"]
        state.heading(self.title, 1)
        self.line.text = c.get("line", "")
        self.status.text = st[0]
        self.status.tooltip = st[1]
        urgent = c.get("st") == "urgent" or c["id"] == "abuse"
        self.urgent_box.visible = urgent
        signs = c.get("signs") or []
        self.signs_panel.items = bm.lis(signs[:SHOWN])
        self._next(c, urgent)
        self.folds_panel.items = self._folds(c, st, signs)
        self.plan_button.visible = bool(state.me())
        self.plan_button.plan_kind, self.plan_button.plan_ref = "condition", c["id"]
        key = "manual/" + c["id"]
        self.foot.show(key)
        self.read_bar.show(c["id"], trust.version(key))

    def _next(self, c, urgent):
        scan = bm.by_id("scans").get(c.get("scan"))
        tools = bm.by_id("tools")
        if urgent and "safety_plan" in tools:
            text, href, sub = "Write a safety plan", "#toolbox/safety_plan", ""
        elif scan:
            text, href = "Take the check", "#scan/" + scan["id"]
            sub = "%s, %s" % (scan.get("time", ""), "a published screener" if scan.get("kind") == "validated" else "our own, not a validated test")
        else:
            tool = next((tools[t] for t in c.get("tools") or [] if t in tools), None)
            if not tool:
                self.next_box.visible = False
                return
            text, href, sub = tool["n"], "#toolbox/" + tool["id"], tool.get("time", "")
        self.next_text.text, self.next_sub.text = text, sub
        state.set_attr(self.next_link, "href", href)

    def _folds(self, c, st, signs):
        folds = [{"h": "When to see a professional", "key": "see", "ul": c.get("see"), "links": [["How to find one", "#help"]]}]
        if len(signs) > SHOWN:
            folds.insert(0, {"h": "More signs", "key": "more", "ul": signs[SHOWN:]})
        tries = bm.rows("tools", c.get("tools"))
        if c.get("bay") == "adhd":
            tries.insert(0, {"href": "#adhd", "title": "Everything for ADHD", "sub": ""})
        folds.append({"h": "What you can try", "key": "try", "ul": c.get("diy"), "rows": tries})
        ps = [c.get("under", ""), st[0] + ": " + st[1]]
        if c.get("myth"):
            ps.append("People say: “%s” %s" % (c["myth"][0], c["myth"][1]))
        folds.append({"h": "What is going on underneath", "key": "under", "ps": [p for p in ps + [c.get("stat", "")] if p]})
        folds.append({"h": "What professionals do", "key": "pro", "ps": [c.get("pro", "")]})
        pairs = content.PAIRS_OF.get(c["id"]) or []
        conds = bm.by_id("conditions")
        other = [i for i in c.get("mix") or [] if i in conds and not any(i in content.MIXUPS[p]["ids"] for p in pairs)]
        if pairs or other:
            folds.append({"h": "Often mixed up with", "rows": [{"href": "#mixups/" + p, "title": content.MIXUPS[p]["title"], "sub": "Side by side"} for p in pairs]
                          + bm.rows("conditions", other), "ps": ["Only a professional who meets you can tell them apart for you."]})
        pats = [p["id"] for p in bm.items("patterns") if c["id"] in (p.get("conds") or [])][:6]
        if pats:
            folds.append({"h": "Where it can come from", "rows": bm.rows("patterns", pats)})
        aka = c.get("aka") or []
        if aka:
            folds.append({"h": "Other names", "ps": [", ".join(aka) + "."]})
        return folds

    def help_click(self, event):
        bm.crisis()
