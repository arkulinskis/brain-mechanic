from anvil import *

from ._anvil_designer import FactoryTemplate
from ... import bm


class Factory(FactoryTemplate):
    """#factory: every upbringing pattern, folded by group, and the Factory Settings / ACEs checks."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        self.folds_panel.items = [{"h": g["name"], "ps": [g["line"]], "rows": bm.rows("patterns", [p["id"] for p in bm.items("patterns") if p["grp"] == g["id"]])}
                                  for g in bm.meta()["FACTORY_GROUPS"]]
