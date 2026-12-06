import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication

from app.ui.main_window import MainWindow


def main():

    app = QApplication(sys.argv)

    # Load stylesheet
    stylesheet_path = Path(__file__).parent / "ui" / "styles.qss"

    with open(stylesheet_path, "r", encoding="utf-8") as file:
        stylesheet = file.read()

    app.setStyleSheet(stylesheet)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()