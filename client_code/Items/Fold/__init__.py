from anvil import *

from ._anvil_designer import FoldTemplate
from ... import bm, state


class Fold(FoldTemplate):
    """One folded part of a page: item = {h, n, ps, ul, links: [[text, href]], rows: [Items.Row], open, help, key}.
    help = True adds the Help now button. key = the part's name for "Read it to me"."""

    def __init__(self, **properties):
        super().__init__(**properties)
        i = self.item
        self.n.visible = bool(i.get("n"))
        self.ps_panel.items = [{"text": p} for p in i.get("ps") or []]
        self.ps_panel.visible = bool(i.get("ps"))
        self.ul_panel.items = bm.lis(i.get("ul"))
        self.ul_panel.visible = bool(i.get("ul"))
        self.rows_panel.items = (i.get("rows") or []) + [{"title": t, "href": h, "sub": ""} for t, h in i.get("links") or []]
        self.rows_panel.visible = bool(self.rows_panel.items)
        self.help_button.visible = bool(i.get("help"))
        self.help_button.text = i.get("help_text") or "Help now"
        if i.get("open"):
            state.set_attr(self, "open", "")
        if i.get("key"):
            state.set_attr(self, "data-read", i["key"])

    @handle("help_button", "click")
    def help_button_click(self, **event_args):
        bm.crisis()
