import json

from anvil import *
from anvil.js import window

from ._anvil_designer import HelpTemplate
from ... import content


class Help(HelpTemplate):
    """#help (Get care): the numbers first (the same ones as Help now), then one next step (the appointment page) and
    everything else folded: who does what, therapies, by country, questions, when to look for someone else."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        self.lines.show("en")
        self.folds_panel.items = list(content.HELP["folds"])  # type: ignore
        lines = [t[1] for t in json.loads(str(window.JSON.stringify(window.BM.READ))).get("help", {}).get("t", []) if t[1] != "lines"]
        self.read_bar.show("help", str(window.BM.hash(window.BMHelp.numbers(lines))) if lines else "")  # hidden when a number changed since
        self.foot.show("help")
