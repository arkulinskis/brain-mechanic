from anvil import *
from anvil.js import window

from ._anvil_designer import KeepLineTemplate


class KeepLine(KeepLineTemplate):
    """One line that says whether this browser keeps what was just entered, and one tap to change it. The app keeps
    nothing about a person unless they ask (theme/assets/bm-quiet.js: BM.keeping)."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self.refresh()

    def refresh(self):
        on = bool(window.BM.keeping())
        self.text.text = "Kept on this device. " if on else "Gone when you close this tab. "
        self.dom_nodes["change"].textContent = "Stop keeping it" if on else "Keep it on this device"

    def change_click(self, event):
        window.BM.setKeeping(not window.BM.keeping())
        self.refresh()
