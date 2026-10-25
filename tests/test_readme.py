from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_the_readme_shows_the_quickstart_example_verbatim():
    example = (ROOT / "examples" / "quickstart.py").read_text().rstrip("\n")
    readme = (ROOT / "README.md").read_text()
    assert f"```python\n{example}\n```" in readme
