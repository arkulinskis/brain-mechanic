from anvil import *
import anvil.js
from anvil.js import window

from ._anvil_designer import ReadBarTemplate


class ReadBar(ReadBarTemplate):
    """"Read it to me": a recorded computer voice with pause, slow and a place marker (theme/assets/bm-quiet.js,
    recordings made by tools/read_aloud.py). show(id, version) stays hidden when the page's text has changed since the
    recording, so the voice never says something the page no longer says."""

    def __init__(self, **properties):
        super().__init__(**properties)
        self.visible = False

    def show(self, ident, version):
        if not version or not window.BM.readable(ident, version):
            self.visible = False
            return
        self.visible = True
        window.BM.readMount(anvil.js.get_dom_node(self), ident, window.document.body)
