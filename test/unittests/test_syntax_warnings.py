"""The skill module must compile without SyntaxWarning."""
import warnings
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


def test_source_compiles_without_a_syntax_warning():
    with warnings.catch_warnings():
        warnings.simplefilter("error", SyntaxWarning)
        compile((REPO / "__init__.py").read_text(), "__init__.py", "exec")
