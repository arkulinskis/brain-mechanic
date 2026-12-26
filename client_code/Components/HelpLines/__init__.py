from anvil import *
import anvil.js
from anvil.js import window

from ._anvil_designer import HelpLinesTemplate


class HelpLines(HelpLinesTemplate):
    """The same numbers as "Help now" (theme/assets/bm-help.js holds them, once), drawn into a page."""

    def __init__(self, **properties):
        super().__init__(**properties)

    def show(self, lang="en"):
        window.BMHelp.into(anvil.js.get_dom_node(self), lang)
