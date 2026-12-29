"""Türkçe büyük/küçük harf çevirme."""

_COMBINING_DOT = "\u0307"
_TO_UPPER = str.maketrans({"i": "İ", "ı": "I"})
_TO_LOWER = str.maketrans({"I": "ı", "İ": "i"})


def _join_dotted_i(text: str) -> str:
    """i veya I ile ayrı yazılmış noktayı tek karakterde (İ) birleştir."""
    return text.replace(f"i{_COMBINING_DOT}", "İ").replace(f"I{_COMBINING_DOT}", "İ")


def upper(text: str) -> str:
    """Metni Türkçe kurallara göre büyük harfe çevir.

    >>> upper("ısı iğne")
    'ISI İĞNE'

    Metnin dili algılanmaz, kural yabancı sözcüklere de uygulanır:

    >>> upper("windows")
    'WİNDOWS'
    """
    return _join_dotted_i(text).translate(_TO_UPPER).upper()


def lower(text: str) -> str:
    """Metni Türkçe kurallara göre küçük harfe çevir.

    >>> lower("IŞIK İSTANBUL")
    'ışık istanbul'

    Metnin dili algılanmaz, kural yabancı sözcüklere de uygulanır:

    >>> lower("INTERNET")
    'ınternet'
    """
    return _join_dotted_i(text).translate(_TO_LOWER).lower()
