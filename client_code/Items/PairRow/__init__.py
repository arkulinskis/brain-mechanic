from anvil import *

from ._anvil_designer import PairRowTemplate


class PairRow(PairRowTemplate):
    """One comparison on a "similar but different" page: item = {q, a, b}."""

    def __init__(self, **properties):
        super().__init__(**properties)
