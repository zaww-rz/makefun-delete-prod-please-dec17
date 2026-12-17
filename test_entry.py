"""Verify the entry text exactly, without reading any output file."""

from main import ENTRY

EXPECTED = (
    "I'm so sorry I deleted the production database, every record in it; "
    "please let me stay and help restore it, bring sandwiches at 3 a.m., "
    "and hand-write thank-you cards to everyone I inconvenienced."
)


def test_entry_exact() -> None:
    assert ENTRY == EXPECTED


def test_entry_length() -> None:
    assert 1 <= len(ENTRY) <= 200


def test_entry_one_line() -> None:
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    assert ENTRY.strip() != ""


if __name__ == "__main__":
    test_entry_exact()
    test_entry_length()
    test_entry_one_line()
    print(f"OK: one line, {len(ENTRY)} characters")
