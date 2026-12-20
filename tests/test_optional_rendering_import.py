"""Registry use must not initialize the optional native GMT renderer."""
import subprocess
import sys
from pathlib import Path


def test_registry_can_be_used_without_importing_pygmt():
    root = Path(__file__).resolve().parents[1]
    code = """
import importlib.abc, sys
class BlockRenderer(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname == 'pygmt' or fullname.startswith('pygmt.'):
            raise AssertionError('Registry imported the optional GMT renderer')
sys.meta_path.insert(0, BlockRenderer())
from tectonverse.visual.palette import PaletteRegistry
assert len(PaletteRegistry()) == 102
assert 'pygmt' not in sys.modules
"""
    result = subprocess.run([sys.executable, "-c", code], cwd=root,
                            text=True, capture_output=True, timeout=30)
    assert result.returncode == 0, result.stderr
