from seedsigner.models.eff_wordlist import get_eff_wordlist


def test_eff_wordlist_integrity():
    """
    The bundled EFF long wordlist must exactly match the official published list:
    https://www.eff.org/files/2016/07/18/eff_large_wordlist.txt
    (word column only, lowercase, alphabetically sorted).
    """
    wordlist = get_eff_wordlist()

    assert len(wordlist) == 7776
    assert len(set(wordlist)) == 7776
    assert wordlist == sorted(wordlist)
    assert all(w == w.lower() for w in wordlist)
    assert max(len(w) for w in wordlist) == 9

    allowed_chars = set("abcdefghijklmnopqrstuvwxyz-")
    assert all(set(w) <= allowed_chars for w in wordlist)

    # Confirm the known hyphenated entries are present; these are why the on-screen
    # alphabet must include "-" and not just a-z.
    assert {"drop-down", "felt-tip", "t-shirt", "yo-yo"} <= set(wordlist)


def test_eff_wordlist_is_cached():
    assert get_eff_wordlist() is get_eff_wordlist()
