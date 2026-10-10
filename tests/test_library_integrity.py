"""Integrity checks for the published strategy libraries (standard library only).

Run from the repository root with:

    python -m pytest tests/test_library_integrity.py -q

The Gemini 3.1 Pro Prose/Refine libraries were published truncated (21 and 7
classes instead of 75) in v1.0 to v3.0 of this package, and the integrity
manifest did not verify against the release archive. These tests fail if
either happens again.
"""
import ast
import hashlib
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
ATTITUDES = ("Aggressive", "Cooperative", "Neutral")

# Every library the protocol specifies as 75 strategies (25 per attitude).
# The *_robust.py files are a 10% reconversion sample and are not included.
FULL_LIBRARIES = sorted(
    p for p in (ROOT / "strategies").glob("*_75*.py")
    if not p.stem.endswith("_robust"))


def class_names(path):
  tree = ast.parse(path.read_text(encoding="utf-8"))
  return [node.name for node in tree.body if isinstance(node, ast.ClassDef)]


def test_all_expected_libraries_are_present():
  # 8 models x 3 prompts x {clean, noise}
  assert len(FULL_LIBRARIES) == 48


@pytest.mark.parametrize("path", FULL_LIBRARIES, ids=lambda p: p.name)
def test_library_has_25_strategies_per_attitude(path):
  names = class_names(path)
  for attitude in ATTITUDES:
    expected = {f"{attitude}_{i}" for i in range(1, 26)}
    found = {n for n in names if n.startswith(attitude + "_")}
    assert found == expected, (
        f"{path.name}: {attitude} has {len(found)} classes, expected 25")


def test_checksums_manifest_matches_the_files():
  entries = re.findall(r"^([0-9a-f]{64})  (\S+)$",
                       (ROOT / "CHECKSUMS.txt").read_text(encoding="utf-8"),
                       re.M)
  assert len(entries) == 26
  mismatched = [name for digest, name in entries
                if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest]
  assert not mismatched, f"CHECKSUMS.txt does not match: {mismatched}"
