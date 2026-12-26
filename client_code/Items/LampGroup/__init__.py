from anvil import *

from ._anvil_designer import LampGroupTemplate
from ... import state


class LampGroup(LampGroupTemplate):
    """One system's warning lights on the Diagnose board, folded: item = {id, title, lamps, open, host}."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self.lamps_panel.items = self.item["lamps"]
        if self.item.get("open"):
            state.set_attr(self, "open", "")
        self.item["host"].groups[self.item["id"]] = self
        self.count(len([l for l in self.item["lamps"] if l["on"]]))

    def count(self, n):
        self.n.text = "%d on" % n if n else ""
