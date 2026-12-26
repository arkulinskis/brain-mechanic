from anvil import *

from ._anvil_designer import ReadingTemplate
from ... import bm, content, router, state


class Reading(ReadingTemplate):
    """The quiet reading pages: one thought, the rest folded. Words live in content.py and content_fr.py.
    #mixups and #mixups/<pair> (similar but different), #care and #care/<partner|parent|friend>, #affordable,
    #fr, #fr/help, #fr/safety, #fr/manual/<id> (Québec French)."""

    def __init__(self, args=(), address="", **properties):
        super().__init__(**properties)
        args = list(args)
        self.pair_part.visible = self.lines_part.visible = self.next_part.visible = self.signs_part.visible = False
        self.fr_note.visible = False
        self.rows_panel.items, self.folds_panel.items = [], []
        if address == "fr":
            self._french(args)
            return
        kind = {"mixups": content.MIXUPS, "care": content.CARE}.get(address)
        if kind is None:
            self._page(content.AFFORDABLE, address, "#help", "Get care")
        elif args and args[0] in kind:
            self._page(kind[args[0]], address + "/" + args[0], "#" + address, "Similar but different" if address == "mixups" else "For someone I care about")
        elif address == "mixups":
            self._list("Similar but different", "Two things that people often mix up, side by side. Which two?", "#manual", "Manual",
                       [{"href": "#mixups/" + k, "title": m["title"], "sub": ""} for k, m in kind.items()])
        else:
            self._list("For someone I care about", "You noticed, and you’re here. That already counts. Who is it?", "#help", "Get care",
                       [{"href": "#care/" + k, "title": t, "sub": ""} for k, t in (("partner", "My partner"), ("parent", "My child or teenager"), ("friend", "My friend"))]
                       + [{"href": "#adhd/loved", "title": "Someone with ADHD", "sub": ""}])

    def _head(self, title, lead, back, back_text):
        self.page_title = title
        self.title.text, self.lead.text, self.back_text.text = title, lead, back_text
        state.heading(self.title, 1)
        self.lead.visible = bool(lead)
        state.set_attr(self.back_link, "href", back)

    def _list(self, title, lead, back, back_text, rows, lang="en"):
        self._head(title, lead, back, back_text)
        self.rows_panel.items = rows
        self.foot.visible = False

    def _page(self, d, key, back, back_text, lang="en"):
        self._head(d["title"], d.get("lead", ""), back, back_text)
        if d.get("rows"):
            self.pair_part.visible = True
            self.pair_a.text, self.pair_b.text = d["a"], d["b"]
            state.heading(self.pair_a, 2)
            state.heading(self.pair_b, 2)
            self.pairs_panel.items = [{"q": r[0], "a": r[1], "b": r[2]} for r in d["rows"]]
            self.tell.text = d["tell"]
            conds = bm.by_id("conditions")
            self.rows_panel.items = [{"href": "#manual/" + i, "title": "The page about " + conds[i]["n"], "sub": ""} for i, name in zip(d["ids"], (d["a"], d["b"])) if i in conds]
        self.folds_panel.items = d.get("folds") or []
        self.foot.show(key, lang)

    # ---- Québec French
    def _french(self, args):
        from ... import content_fr as F
        what = args[0] if args else ""
        if what == "manual" and len(args) > 1 and args[1] in F.MANUAL:
            d = F.MANUAL[args[1]]
            self._page(d, "manual/" + args[1], "#fr", "Accueil", "fr")
            self.signs_part.visible = True
            self.signs_cap.text = "À quoi cela peut ressembler"
            state.heading(self.signs_cap, 2)
            self.signs_panel.items = bm.lis(d["signs"])
            self._next(*d["next"])
            state.set_attr(self.other_lang, "href", "#manual/" + args[1])
        elif what in ("help", "safety"):
            self._page(F.PAGES[what], what, "#fr", "Accueil", "fr")
            if what == "help":
                self.lines_part.visible = True
                self.lines.show("fr")
        else:
            d = F.PAGES["home"]
            self._page(d, "home", "#fr", "Accueil", "fr")
            self.back_link.visible = False
            self.rows_panel.items = [{"href": h, "title": t, "sub": s} for t, h, s in d["links"]]
        self.fr_note.visible = True
        self.fr_note_text.text = F.NOTE

    def _next(self, text, href):
        self.next_part.visible = True
        self.next_text.text = text
        state.set_attr(self.next_link, "href", href)
