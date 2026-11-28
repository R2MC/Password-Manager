import csv

ENTRIES_FILE = "entries.csv"
# Each row: owner, site, username, password, url, notes

#cleanup of save_entry()
#were done with AI assistance (Claude), disclosed per course policy.


def read_all_rows() -> list[list[str]]:
    """Return every row in the entries file, or an empty list if there is no file yet."""
    try:
        with open(ENTRIES_FILE, "r", newline="") as file:
            reader = csv.reader(file)
            return list(reader)
    except FileNotFoundError:
        return []


def write_all_rows(rows: list[list[str]]) -> None:
    """Replace the entries file with the given rows."""
    with open(ENTRIES_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)


def is_match(row: list[str], owner: str, site: str) -> bool:
    """Return True if the row belongs to this owner and site (site is not case-sensitive)."""
    return len(row) >= 2 and row[0] == owner and row[1].lower() == site.lower()


def load_entries(owner: str) -> list[list[str]]:
    """Return every saved row that belongs to this owner."""
    entries = []
    for row in read_all_rows():
        if len(row) == 6 and row[0] == owner:
            entries.append(row)
    return entries


def save_entry(owner: str, site: str, username: str, password: str, url: str, notes: str) -> bool:
    """Save an entry. Return True if it replaced an existing one with the same site."""
    new_rows = []
    replaced = False
    for row in read_all_rows():
        if is_match(row, owner, site):
            replaced = True
        else:
            new_rows.append(row)

    new_rows.append([owner, site, username, password, url, notes])
    write_all_rows(new_rows)
    return replaced


def delete_entry(owner: str, site: str) -> None:
    """Remove the entry for this owner and site."""
    rows = read_all_rows()
    if not rows:
        return

    new_rows = []
    for row in rows:
        if not is_match(row, owner, site):
            new_rows.append(row)

    write_all_rows(new_rows)
