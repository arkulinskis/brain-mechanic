from anvil import *

from ._anvil_designer import WaitWeekTemplate
from ... import state


class WaitWeek(WaitWeekTemplate):
    """One week of the waiting-room route, folded: item = {badge, title, why, steps, open}."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self.steps_panel.items = self.item["steps"]
        if self.item.get("open"):
            state.set_attr(self, "open", "")
