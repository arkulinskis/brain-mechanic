from anvil import *

from ._anvil_designer import HelpTemplate
from ... import content


class Help(HelpTemplate):
    """#help (Get care): the numbers first (the same ones as Help now), then one next step (the appointment page) and
    everything else folded: who does what, therapies, by country, questions, when to look for someone else."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        self.lines.show("en")
        self.folds_panel.items = list(content.HELP["folds"])  # type: ignore
        self.foot.show("help")
