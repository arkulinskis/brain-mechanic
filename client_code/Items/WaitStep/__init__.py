from anvil import *
import anvil.js

from ._anvil_designer import WaitStepTemplate
from ... import bm, state


class WaitStep(WaitStepTemplate):
    """One step of the waiting-room route, one row: item = {kind, title, line, href, done, status}. Check steps tick
    themselves from results in this browser and, for members, the logbook. The help step opens "Help now"."""

    def __init__(self, **properties):
        super().__init__(**properties)
        i = self.item
        self.sub.text = i.get("status") or ("Done" if i.get("done") else "")
        self.sub.visible = bool(self.sub.text)
        self.tick.visible = bool(i.get("done"))
        if i.get("kind") == "brake":
            state.set_attr(self.link, "href", "#help")
            anvil.js.get_dom_node(self.link).addEventListener("click", anvil.js.report_exceptions(self._help))
        elif i.get("href"):
            state.set_attr(self.link, "href", i["href"])
        else:
            anvil.js.get_dom_node(self.link).removeAttribute("href")

    def _help(self, event):
        event.preventDefault()
        bm.crisis()
