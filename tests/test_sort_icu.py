"""sort_key sonuçlarını ICU'nun Türkçe sıralamasıyla karşılaştırır.

PyICU yalnızca Linux'ta, `uv sync --group icu` ile kurulur. HARFCE_REQUIRE_ICU
ayarlıysa eksik ICU testi atlatmaz, başarısız eder. CI bunu kullanır.
"""

import importlib
import os
import random

import pytest

import harfce

if os.environ.get("HARFCE_REQUIRE_ICU"):
    icu = importlib.import_module("icu")
else:
    icu = pytest.importorskip("icu", reason="PyICU kurulu değil (uv sync --group icu)")

COLLATOR = icu.Collator.createInstance(icu.Locale("tr"))

# Î bilerek dışarıda: test_capital_i_circumflex_differs_from_icu_on_purpose.
CHARACTERS = "abcçdefgğhıijklmnoöpqrsştuüvwxyzâîûABCÇDEFGĞHIİJKLMNOÖPQRSŞTUÜVWXYZÂÛ0123456789 "


def icu_compare(a: str, b: str) -> int:
    return int(COLLATOR.compare(a, b))


def our_compare(a: str, b: str) -> int:
    key_a, key_b = harfce.sort_key(a), harfce.sort_key(b)
    return (key_a > key_b) - (key_a < key_b)


def test_every_character_pair_matches_icu() -> None:
    differences = [
        (a, b) for a in CHARACTERS for b in CHARACTERS if our_compare(a, b) != icu_compare(a, b)
    ]
    assert differences == []


def test_random_words_match_icu() -> None:
    rng = random.Random(20261229)
    differences = []
    for _ in range(20_000):
        # Küçük bir harf havuzu, ortak önek ve yalnızca aksan/büyüklük farkı olasılığını artırır.
        pool = rng.sample(CHARACTERS, rng.choice([3, 6, len(CHARACTERS)]))
        a, b = ("".join(rng.choices(pool, k=rng.randint(0, 6))) for _ in range(2))
        if our_compare(a, b) != icu_compare(a, b):
            differences.append((a, b))
    assert differences == []


def test_capital_i_circumflex_differs_from_icu_on_purpose() -> None:
    # ICU, Î harfini noktasız I'nın aksanlısı sayar ve i'den önceye koyar.
    assert icu_compare("Î", "i") == -1
    assert our_compare("Î", "i") == 1
