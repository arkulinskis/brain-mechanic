from anvil import *

from ._anvil_designer import SheetBlockTemplate
from ... import bm


class SheetBlock(SheetBlockTemplate):
    """One part of the appointment page: item = {h, ps, ul}, the person's own words."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self.text.text = "\n".join(self.item.get("ps") or [])
        self.text.visible = bool(self.item.get("ps"))
        self.ul_panel.items = bm.lis(self.item.get("ul"))
        self.ul_panel.visible = bool(self.item.get("ul"))
