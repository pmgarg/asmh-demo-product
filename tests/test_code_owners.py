"""Every file of this repository has an owner who approves its changes."""
from pathlib import Path


def test_everything_has_an_owner():
    rules = [x.split() for x in Path(".github/CODEOWNERS").read_text().splitlines() if x.strip() and not x.startswith("#")]
    assert any(r[0] == "*" and len(r) > 1 and r[1].startswith("@") for r in rules)
