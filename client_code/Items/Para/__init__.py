from anvil import *

from ._anvil_designer import ParaTemplate


class Para(ParaTemplate):
    """One paragraph: item = {text}."""

    def __init__(self, **properties):
        super().__init__(**properties)
