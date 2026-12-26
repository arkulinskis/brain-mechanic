import anvil.js
from anvil import *

from ._anvil_designer import LineRowTemplate
from ... import state


class LineRow(LineRowTemplate):
    """One crisis line in Admin > Help lines: item = {id, name, region, numbers, note, src, checked, old, days}. "Still
    right" writes today's date (help_line_checked); "Help now" shows it to everyone."""

    def __init__(self, **properties):
        super().__init__(**properties)
        i = self.item
        self.name.text = "%s, %s" % (i["region"], i["name"])
        self.numbers.text = i["numbers"] + ". " + i["note"]
        self._when(i["checked"], i["old"])
        state.set_attr(self.src, "href", i["src"])

    def _when(self, day, old):
        self.when.text = "Last checked %s%s" % (day, ". Time to look again." if old else "")
        self.when.role = ["bmq-soft", "bmq-old"] if old else ["bmq-soft"]

    @handle("ok_button", "click")
    def ok_button_click(self, **event_args):
        r = state.call("help_line_checked", self.item["id"])
        if r is not None:
            self._when(r["dates"][self.item["id"]], False)
            self.ok_button.enabled = False
            self.ok_button.text = "Noted"
