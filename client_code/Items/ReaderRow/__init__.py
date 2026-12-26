from anvil import *

from ._anvil_designer import ReaderRowTemplate
from ... import state


class ReaderRow(ReaderRowTemplate):
    """One reader's note in Admin > Readers: item = {id, head, line, status}."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self.line.visible = bool(self.item.get("line"))
        self.read_button.visible = self.item.get("status") == "new"

    def _set(self, status):
        if state.call("reader_note_status", self.item["id"], status) is not None:
            self.parent.raise_event("x-changed")

    @handle("read_button", "click")
    def read_button_click(self, **event_args):
        self._set("read")

    @handle("delete_button", "click")
    def delete_button_click(self, **event_args):
        self._set("delete")
