from anvil import *

from ._anvil_designer import ToolboxTemplate
from ... import bm

NOW = ["breath_sigh", "ground_54321", "tipp"]


class Toolbox(ToolboxTemplate):
    """#toolbox: three tools for right now, then every tool, folded by drawer."""

    def __init__(self, args=(), **properties):
        super().__init__(**properties)
        self.now_panel.items = bm.rows("tools", NOW)
        self.folds_panel.items = [{"h": c["name"], "rows": bm.rows("tools", [t["id"] for t in bm.items("tools") if t["cat"] == c["id"]])}
                                  for c in bm.meta()["TOOL_CATS"] if any(t["cat"] == c["id"] for t in bm.items("tools"))]
