from anvil import *

from ._anvil_designer import ReviewRowTemplate
from ... import state


class ReviewRow(ReviewRowTemplate):
    """One review in Admin > Reviews: item = {id, title, who, state, stands}."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self.withdraw_button.visible = bool(self.item.get("stands"))

    @handle("withdraw_button", "click")
    def withdraw_button_click(self, **event_args):
        if confirm("The page goes back to “Not yet reviewed”. The entry stays in this list.", title="Withdraw this review?",
                   buttons=[("Cancel", False), ("Withdraw", True)], role="app-dialog"):
            if state.call("review_withdraw", self.item["id"]) is not None:
                self.parent.raise_event("x-changed")
