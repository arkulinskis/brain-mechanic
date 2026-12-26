from anvil import *

from ._anvil_designer import SourceTemplate
from ... import state


class Source(SourceTemplate):
    """A source's name as a link in a sentence: item = {href, text}."""

    def __init__(self, **properties):
        super().__init__(**properties)
        state.set_attr(self, "href", self.item["href"])
