import sys

import pytest

import harfce


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("ısı iğne", "ISI İĞNE"),
        ("çğöşü", "ÇĞÖŞÜ"),
        ("windows", "WİNDOWS"),
        ("", ""),
    ],
)
def test_upper_uses_turkish_i(text: str, expected: str) -> None:
    assert harfce.upper(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("IŞIK İSTANBUL", "ışık istanbul"),
        ("ÇĞÖŞÜ", "çğöşü"),
        ("", ""),
    ],
)
def test_lower_uses_turkish_i(text: str, expected: str) -> None:
    assert harfce.lower(text) == expected


# "İ".lower() Python'da "i" + U+0307 üretir, bu yüzden iki biçim de gerçek veride görülür.
@pytest.mark.parametrize("dotted_i", ["i\u0307", "I\u0307"])
def test_combining_dot_is_absorbed(dotted_i: str) -> None:
    assert harfce.upper(f"{dotted_i}zmir") == "İZMİR"
    assert harfce.lower(f"{dotted_i}ZMİR") == "izmir"


def test_combining_dot_on_other_letters_is_kept() -> None:
    assert harfce.upper("z\u0307") == "Z\u0307"
    assert harfce.lower("Z\u0307") == "z\u0307"


def test_other_letters_match_builtin_behaviour() -> None:
    others = [c for c in map(chr, range(sys.maxunicode + 1)) if c.isalpha() and c not in "iIıİ"]
    assert [c for c in others if harfce.upper(c) != c.upper()] == []
    assert [c for c in others if harfce.lower(c) != c.lower()] == []


def test_context_dependent_builtin_rules_are_kept() -> None:
    assert harfce.upper("straße") == "STRASSE"
    assert harfce.lower("ΟΔΟΣ") == "οδος"
