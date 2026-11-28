from PyQt6.QtWidgets import QApplication

from logic import Logic


def main() -> None:
    """Create the application, show the login window, and start the event loop."""
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()


if __name__ == "__main__":
    main()