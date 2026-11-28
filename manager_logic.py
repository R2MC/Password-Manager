from PyQt6.QtWidgets import *
from manager_gui import *
from entries import *
from generator import *

# save(), refresh_table(), and the search filter were written with AI assistance (Claude), disclosed per course policy.



class ManagerLogic(QMainWindow, Ui_MainWindow):
    def __init__(self, username: str) -> None:
        """Set up the password manager window for the logged-in user."""
        super().__init__()
        self.setupUi(self)
        self.username = username
        self.entries = []

        self.setWindowTitle("Password Manager - " + username)
        self.entriesTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        self.saveButton.clicked.connect(lambda: self.save())
        self.addButton.clicked.connect(lambda: self.add())
        self.deleteButton.clicked.connect(lambda: self.delete())
        self.copyButton.clicked.connect(lambda: self.copy())
        self.generateButton.clicked.connect(lambda: self.generate())
        self.searchLineEdit.textChanged.connect(lambda: self.refresh_table())
        self.entriesTable.cellClicked.connect(lambda row, column: self.show_entry(row))

        self.refresh_table()

    def refresh_table(self) -> None:
        """Load this user's entries that match the search box and show them in the table."""
        search = self.searchLineEdit.text().strip().lower()

        self.entries = []
        for entry in load_entries(self.username):
            if search in entry[1].lower():
                self.entries.append(entry)
        self.entries.sort(key=lambda entry: entry[1].lower())

        self.entriesTable.setRowCount(len(self.entries))
        for row in range(len(self.entries)):
            entry = self.entries[row]
            self.entriesTable.setItem(row, 0, QTableWidgetItem(entry[1]))
            self.entriesTable.setItem(row, 1, QTableWidgetItem(entry[2]))
            self.entriesTable.setItem(row, 2, QTableWidgetItem(entry[4]))

    def show_entry(self, row: int) -> None:
        """Fill the detail boxes with the entry in the clicked table row."""
        entry = self.entries[row]
        self.siteLineEdit.setText(entry[1])
        self.usernameLineEdit.setText(entry[2])
        self.passwordLineEdit.setText(entry[3])
        self.uRLLineEdit.setText(entry[4])
        self.notesPlainTextEdit.setPlainText(entry[5])

    def save(self) -> None:
        """Check the detail boxes, save the entry to the file, and refresh the table."""
        site = self.siteLineEdit.text().strip()
        username = self.usernameLineEdit.text().strip()
        password = self.passwordLineEdit.text()
        url = self.uRLLineEdit.text().strip()
        notes = self.notesPlainTextEdit.toPlainText()

        if site == "" or password == "":
            self.statusbar.showMessage("Please enter a site and password.")
            return

        try:
            replaced = save_entry(self.username, site, username, password, url, notes)
        except OSError:
            self.statusbar.showMessage("Could not save. Is entries.csv open in another program?")
            return

        if replaced:
            self.statusbar.showMessage("Password updated")
        else:
            self.statusbar.showMessage("Password saved")
        self.refresh_table()

    def clear_boxes(self) -> None:
        """Empty all of the detail boxes."""
        self.siteLineEdit.clear()
        self.usernameLineEdit.clear()
        self.passwordLineEdit.clear()
        self.uRLLineEdit.clear()
        self.notesPlainTextEdit.clear()

    def add(self) -> None:
        """Clear the detail boxes so the user can type a new entry."""
        self.clear_boxes()
        self.entriesTable.clearSelection()
        self.siteLineEdit.setFocus()
        self.statusbar.showMessage("Type the new entry, then click Save.")

    def delete(self) -> None:
        """Ask the user, then delete the selected entry from the file."""
        row = self.entriesTable.currentRow()
        if row < 0 or row >= len(self.entries):
            self.statusbar.showMessage("Click an entry in the table first.")
            return

        site = self.entries[row][1]
        answer = QMessageBox.question(self, "Delete Entry", "Delete the entry for " + site + "?")
        if answer != QMessageBox.StandardButton.Yes:
            return

        try:
            delete_entry(self.username, site)
        except OSError:
            self.statusbar.showMessage("Could not delete. Is entries.csv open in another program?")
            return

        self.clear_boxes()
        self.refresh_table()
        self.statusbar.showMessage(site + " deleted")

    def copy(self) -> None:
        """Copy the password in the password box to the clipboard."""
        password = self.passwordLineEdit.text()
        if password == "":
            self.statusbar.showMessage("There is no password to copy.")
        else:
            QApplication.clipboard().setText(password)
            self.statusbar.showMessage("Password copied to clipboard")

    def generate(self) -> None:
        """Put a new random password in the password box."""
        self.passwordLineEdit.setText(generate_password())
        self.statusbar.showMessage("New password generated. Click Save to keep it.")
