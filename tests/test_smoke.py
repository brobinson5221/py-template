import sys
import tomllib
from pathlib import Path

PYPROJECT = Path(__file__).parent.parent / "pyproject.toml"


def test_python_meets_project_floor() -> None:
    """Keeps pytest from collecting nothing; replace it with real tests."""
    requires = tomllib.loads(PYPROJECT.read_text("utf-8"))["project"]["requires-python"]
    major, minor = requires.removeprefix(">=").split(".")

    assert sys.version_info >= (int(major), int(minor))
