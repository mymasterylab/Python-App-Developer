import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QPushButton, QLabel, QLineEdit, QSlider, QCheckBox,
    QColorDialog, QFileDialog
)
from PySide6.QtCore import Qt

class ThemeForge(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Theme Forge")
        self.resize(650, 380)

        # 1. All settings in one simple dictionary
        self.theme = {"main": "#4F46E5", "accent": "#06B6D4", "radius": 8, "dark": True}

        # 2. Left panel (Controls)
        left = QVBoxLayout()
        btn_main = QPushButton("Main Colour")
        btn_accent = QPushButton("Accent Colour")
        self.radius = QSlider(Qt.Horizontal)
        self.radius.setRange(0, 20)
        self.radius.setValue(8)
        self.dark = QCheckBox("Dark Mode")
        self.dark.setChecked(True)
        btn_save = QPushButton("Save theme.qss")

        for w in [btn_main, btn_accent, QLabel("Roundness"), self.radius, self.dark, btn_save]:
            left.addWidget(w)

        # 3. Right panel (Preview)
        self.preview = QWidget()
        right = QVBoxLayout(self.preview)
        for w in [QLabel("Live Preview"), QLineEdit("Type here..."), QPushButton("Sample Button")]:
            right.addWidget(w)

        # 4. Put panels side by side
        layout = QHBoxLayout(self)
        layout.addLayout(left)
        layout.addWidget(self.preview, stretch=1)

        # 5. Connect signals to slots
        btn_main.clicked.connect(lambda: self.pick_color("main"))
        btn_accent.clicked.connect(lambda: self.pick_color("accent"))
        self.radius.valueChanged.connect(self.apply_theme)
        self.dark.stateChanged.connect(self.apply_theme)
        btn_save.clicked.connect(self.save_theme)

        self.apply_theme()

    def pick_color(self, key):
        color = QColorDialog.getColor()
        if color.isValid():
            self.theme[key] = color.name()
            self.apply_theme()

    def apply_theme(self):
        self.theme["radius"] = self.radius.value()
        bg, text = ("#0F172A", "#FFFFFF") if self.dark.isChecked() else ("#F1F5F9", "#0F172A")
        self.qss = f"""
            QWidget {{ background: {bg}; color: {text}; font-size: 14px; }}
            QPushButton {{ background: {self.theme['main']}; color: white; border-radius: {self.theme['radius']}px; padding: 8px; }}
            QPushButton:hover {{ background: {self.theme['accent']}; }}
        """
        self.preview.setStyleSheet(self.qss)

    def save_theme(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save", "theme.qss", "QSS (*.qss)")
        if path:
            open(path, "w").write(self.qss)

app = QApplication(sys.argv)
win = ThemeForge()
win.show()
sys.exit(app.exec())