import functools
import pathlib
from typing import List


@functools.lru_cache(maxsize=1)
def get_eff_wordlist() -> List[str]:
    """
    Loads the official EFF long wordlist (7,776 words) used for Diceware-style
    BIP-39 passphrase entry. Source: https://www.eff.org/dice
    """
    path = pathlib.Path(__file__).resolve().parent.parent / "resources" / "wordlists" / "eff_large_wordlist.txt"
    with open(path, "r") as f:
        return [line.strip() for line in f if line.strip()]
