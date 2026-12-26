from anvil import *

from ._anvil_designer import RowTemplate
from ... import state


class Row(RowTemplate):
    """One quiet line that is a link: item = {href, title, sub}. External links open in a new tab."""

    def __init__(self, **properties):
        super().__init__(**properties)
        i = self.item
        state.set_attr(self, "href", i["href"])
        if str(i["href"]).startswith("http"):
            state.set_attr(self, "target", "_blank")
            state.set_attr(self, "rel", "noopener")
        self.sub.visible = bool(i.get("sub"))
