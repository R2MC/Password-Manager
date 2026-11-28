import csv
import hashlib

ACCOUNTS_FILE = "account.csv"


def hash_password(password: str) -> str:
    """Return the SHA-256 hash of the password as a string."""
    return hashlib.sha256(password.encode()).hexdigest()


def create_account(username: str, password: str) -> bool:
    """Add a new account to the CSV. Return False if the username is already taken."""
    try:
        with open(ACCOUNTS_FILE, "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if row and row[0] == username:
                    return False
    except FileNotFoundError:
        pass

    with open(ACCOUNTS_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([username, hash_password(password)])

    return True


def check_login(username: str, password: str) -> bool:
    """Return True if the username and password match an account in the CSV."""
    try:
        with open(ACCOUNTS_FILE, "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 2 and row[0] == username and row[1] == hash_password(password):
                    return True
    except FileNotFoundError:
        return False

    return False