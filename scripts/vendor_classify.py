"""Classify a file as belonging to a manufacturer, by explicit word.

Word boundaries stop substrings from matching: 'nvent' must not match 'Inventory' or
'Convention', and 'hammond' must not match an unrelated word. Used when sorting
downloaded files into vendor folders; a non-vendor file must classify as [].
"""
import re

VENDOR_PATTERNS = {
    'siemens': r'\bsiemens\b|\bSIEMENSKinControl\b|\b(6ES7|6AV|6EP|6GK|3RV|3RT|3RH|3RA|3TK|3TH|3SK|3SU|3VA|8WD)\d|\bG_ST70_XX_',
    'phoenix': r'\bphoenix\b|\bval-sec\b',
    'hammond': r'\bhammond\b|\bEN4SD|\bEPG?3036\b',
    'nvent_hoffman': r'\bnvent\b|\bhoffman\b',
    'panduit': r'\bpanduit\b|\bpanelmax\b',
    'weidmuller': r'\bweidm\w*|\b1933750000\b|\b1875210000\b',
    'pilz': r'\bpilz\b',
    'schmersal': r'\bschmersal\b',
    'wago': r'\bwago\b',
    'citel': r'\bcitel\b',
    'erico': r'\berico\b',
}
_COMPILED = {k: re.compile(v, re.IGNORECASE) for k, v in VENDOR_PATTERNS.items()}


def classify(text: str) -> list:
    return [vendor for vendor, rx in _COMPILED.items() if rx.search(text)]
