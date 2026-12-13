from records import clean_records


def test_removes_blank_entries():
    assert clean_records(["a", "", "b"]) == ["a", "b"]


def test_removes_entries_with_only_spaces():
    assert clean_records(["a", "   ", "b"]) == ["a", "b"]
