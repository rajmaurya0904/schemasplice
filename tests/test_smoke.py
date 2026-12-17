"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import schemasplice


def test_version_is_set() -> None:
    assert schemasplice.__version__
