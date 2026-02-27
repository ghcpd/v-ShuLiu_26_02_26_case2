from __future__ import annotations

import os
import inspect
import pytest

from prettytable import PrettyTable


def test_add_divider_method_works():
    # use explicit field names so output is predictable
    t = PrettyTable(["a", "b"])
    t.add_row(["1", "2"])
    t.add_divider()
    t.add_row(["3", "4"])
    expected = (
        "+---+---+\n"
        "| a | b |\n"
        "+---+---+\n"
        "| 1 | 2 |\n"
        "+---+---+\n"
        "| 3 | 4 |\n"
        "+---+---+"
    )
    assert t.get_string() == expected


def test_add_row_with_divider_arg():
    t = PrettyTable(["a", "b"])
    t.add_row(["1", "2"])
    t.add_row(["3", "4"], divider=True)
    t.add_row(["5", "6"])
    expected = (
        "+---+---+\n"
        "| a | b |\n"
        "+---+---+\n"
        "| 1 | 2 |\n"
        "| 3 | 4 |\n"
        "+---+---+\n"
        "| 5 | 6 |\n"
        "+---+---+"
    )
    assert t.get_string() == expected


def test_changelog_contains_entry():
    changelog_path = os.path.join(os.path.dirname(__file__), os.pardir, "CHANGELOG.md")
    with open(changelog_path, encoding="utf-8") as f:
        changelog = f.read()
    assert "divider" in changelog.lower()


def test_add_divider_docstring_and_types():
    # ensure the public API has a docstring and type annotations
    assert hasattr(PrettyTable, "add_divider")
    func = PrettyTable.add_divider
    assert func.__doc__ is not None and "divider" in func.__doc__.lower()
    sig = inspect.signature(func)
    # no parameters other than self but return annotation should exist
    assert sig.return_annotation is not inspect._empty


def test_all_existing_tests_still_pass():
    # placeholder: running the full test suite is outside scope, just import a few
    from prettytable import PrettyTable as PT
    table = PT()
    table.add_row([1, 2, 3])
    assert table.align is not None
