import re
from typing import Optional


def clean_cuit(raw_cuit: Optional[str]) -> Optional[str]:
    """Quita guiones, espacios y caracteres no numéricos; devuelve 11 dígitos o None."""
    if raw_cuit is None:
        return None
    cleaned = re.sub(r"\D", "", str(raw_cuit))
    return cleaned if len(cleaned) == 11 else None


def is_valid_cuit(raw_cuit: Optional[str]) -> bool:
    """Valida un CUIT/CUIL argentino con el algoritmo oficial de dígito verificador (módulo 11)."""
    cuit = clean_cuit(raw_cuit)
    if not cuit:
        return False

    multipliers = [5, 4, 3, 2, 7, 6, 5, 4, 3, 2]
    digits = [int(d) for d in cuit]

    total = sum(d * m for d, m in zip(digits[:10], multipliers))
    remainder = total % 11
    expected_check_digit = 11 - remainder

    if expected_check_digit == 11:
        expected_check_digit = 0
    elif expected_check_digit == 10:
        expected_check_digit = 9

    return digits[10] == expected_check_digit
