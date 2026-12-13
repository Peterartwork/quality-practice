def is_blank(entry: str) -> bool:
    return entry.strip() == ""


def clean_records(entries: list[str]) -> list[str]:
    return [entry for entry in entries if not is_blank(entry)]
