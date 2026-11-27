"""Settings and first-run dialogs for NetLens."""
from __future__ import annotations

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QCheckBox, QComboBox, QDialog, QDialogButtonBox, QDoubleSpinBox,
    QFileDialog, QFormLayout, QHBoxLayout, QLabel, QPushButton, QSpinBox,
    QTabWidget, QVBoxLayout, QWidget, QLineEdit,
)

from core.settings import settings
from core.scanner import get_network_interfaces
from ui.i18n import tr
from ui.theme import build_stylesheet, get_theme
from core.version import __version__


def _interfaces() -> list[dict]:
    try:
        return get_network_interfaces() or []
    except Exception:
        return []


def _fill_interface_combo(combo: QComboBox, with_auto: bool = True) -> None:
    if with_auto:
        combo.addItem(tr("Auto"), "")
    for iface in _interfaces():
        name = iface.get("name", "")
        ip = iface.get("ip", "")
        combo.addItem(f"{name} {ip}".strip(), name)


class SettingsDialog(QDialog):
    """Full settings editor.  Changes are persisted on OK / Apply only."""

    themePreview = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr("Settings"))
        self.setMinimumWidth(540)
        self.setStyleSheet(build_stylesheet(get_theme()))
        self._original = settings.all()
        self._loading = True
        self._build_ui()
        self._load()
        self._loading = False

    # ------------------------------------------------------------------ UI
    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(16, 16, 16, 12)
        root.setSpacing(12)

        tabs = QTabWidget()

        tabs.addTab(self._appearance_tab(), tr("Appearance"))
        tabs.addTab(self._network_tab(), tr("Network"))
        tabs.addTab(self._behavior_tab(), tr("Behavior"))
        tabs.addTab(self._language_tab(), tr("Language"))
        tabs.addTab(self._about_tab(), tr("About"))
        root.addWidget(tabs)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
            | QDialogButtonBox.StandardButton.Apply
        )
        buttons.button(QDialogButtonBox.StandardButton.Apply).clicked.connect(self.apply_settings)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        root.addWidget(buttons)

    def _appearance_tab(self) -> QWidget:
        tab = QWidget()
        form = QFormLayout(tab)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        self.theme_combo = QComboBox()
        for label, value in (
            (tr("Dark"), "dark"),
            (tr("Light"), "light"),
            (tr("System"), "system"),
        ):
            self.theme_combo.addItem(label, value)
        self.theme_combo.currentIndexChanged.connect(self._preview_theme)
        form.addRow(tr("Theme"), self.theme_combo)

        self.font_spin = QSpinBox()
        self.font_spin.setRange(10, 20)
        self.font_spin.setSuffix(" px")
        form.addRow(tr("Font size"), self.font_spin)

        self.density_combo = QComboBox()
        self.density_combo.addItem(tr("Comfortable"), "comfortable")
        self.density_combo.addItem(tr("Compact"), "compact")
        form.addRow(tr("Density"), self.density_combo)

        form.addRow(tr("Accent colour"), QLabel(tr("Red (fixed)")))
        return tab

    def _network_tab(self) -> QWidget:
        tab = QWidget()
        form = QFormLayout(tab)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)

        self.iface_combo = QComboBox()
        _fill_interface_combo(self.iface_combo)
        form.addRow(tr("Network interface"), self.iface_combo)

        self.subnet_edit = QLineEdit()
        self.subnet_edit.setPlaceholderText("192.168.1.0/24")
        form.addRow(tr("Default subnet"), self.subnet_edit)

        self.interval_combo = QComboBox()
        for seconds in (30, 60, 120):
            self.interval_combo.addItem(f"{seconds} {tr('seconds')}", seconds)
        form.addRow(tr("Live refresh interval"), self.interval_combo)

        self.timeout_spin = QDoubleSpinBox()
        self.timeout_spin.setRange(0.5, 10.0)
        self.timeout_spin.setSingleStep(0.5)
        self.timeout_spin.setSuffix(" " + tr("seconds"))
        form.addRow(tr("Scan timeout (s)"), self.timeout_spin)

        return tab

    def _behavior_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        layout.setSpacing(12)

        self.auto_scan_chk = QCheckBox(tr("Start scan automatically"))
        self.notifications_chk = QCheckBox(tr("Desktop notifications"))
        layout.addWidget(self.auto_scan_chk)
        layout.addWidget(self.notifications_chk)

        row = QHBoxLayout()
        self.export_edit = QLineEdit()
        self.export_edit.setPlaceholderText(tr("Export folder"))
        browse = QPushButton(tr("Browse..."))
        browse.clicked.connect(self._browse_export)
        row.addWidget(self.export_edit, stretch=1)
        row.addWidget(browse)
        layout.addLayout(row)
        layout.addStretch()
        return tab

    def _language_tab(self) -> QWidget:
        tab = QWidget()
        form = QFormLayout(tab)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        self.lang_combo = QComboBox()
        self.lang_combo.addItem("English", "en")
        self.lang_combo.addItem("Русский", "ru")
        form.addRow(tr("Interface language"), self.lang_combo)
        return tab

    def _about_tab(self) -> QWidget:
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        layout.setSpacing(8)
        for key, value in (
            ("NetLens", ""),
            (tr("Version"), __version__),
            (tr("Author"), "jermiDEV"),
            (tr("License"), "GPL-3.0-or-later"),
        ):
            label = QLabel(f"<b>{key}</b> {value}" if value else f"<b>{key}</b>")
            layout.addWidget(label)
        layout.addSpacing(12)
        note = QLabel(tr("Data is stored in %APPDATA%\\NetLens\\settings.json"))
        note.setWordWrap(True)
        note.setEnabled(False)
        layout.addWidget(note)
        layout.addStretch()
        return tab

    # -------------------------------------------------------------- helpers
    def _browse_export(self) -> None:
        path = QFileDialog.getExistingDirectory(self, tr("Export folder"), self.export_edit.text())
        if path:
            self.export_edit.setText(path)

    def _preview_theme(self) -> None:
        if not self._loading:
            self.themePreview.emit(self.theme_combo.currentData())

    def _load(self) -> None:
        def select(combo: QComboBox, value) -> None:
            index = combo.findData(value)
            combo.setCurrentIndex(index if index >= 0 else 0)

        select(self.theme_combo, settings.get("theme"))
        self.font_spin.setValue(int(settings.get("font_size", 13)))
        select(self.density_combo, settings.get("density"))
        select(self.iface_combo, settings.get("interface", ""))
        self.subnet_edit.setText(settings.get("subnet", ""))
        select(self.interval_combo, settings.get("live_interval", 60))
        self.timeout_spin.setValue(float(settings.get("scan_timeout", 2.0)))
        self.auto_scan_chk.setChecked(bool(settings.get("auto_scan", False)))
        self.notifications_chk.setChecked(bool(settings.get("notifications", True)))
        self.export_edit.setText(settings.get("export_dir", ""))
        select(self.lang_combo, settings.get("language", "en"))

    def apply_settings(self) -> None:
        settings.update(
            {
                "theme": self.theme_combo.currentData(),
                "font_size": self.font_spin.value(),
                "density": self.density_combo.currentData(),
                "interface": self.iface_combo.currentData() or "",
                "subnet": self.subnet_edit.text().strip(),
                "live_interval": int(self.interval_combo.currentData()),
                "scan_timeout": float(self.timeout_spin.value()),
                "auto_scan": self.auto_scan_chk.isChecked(),
                "notifications": self.notifications_chk.isChecked(),
                "export_dir": self.export_edit.text().strip(),
                "language": self.lang_combo.currentData(),
            }
        )
        self._original = settings.all()

    def accept(self) -> None:
        self.apply_settings()
        super().accept()

    def reject(self) -> None:
        # Undo the live theme preview without touching persisted settings.
        self.themePreview.emit(self._original.get("theme", "dark"))
        super().reject()


class FirstRunDialog(QDialog):
    """Non-modal welcome dialog shown once on a fresh install."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr("First run"))
        self.setMinimumWidth(420)
        self.setStyleSheet(build_stylesheet(get_theme()))

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 18)
        layout.setSpacing(14)

        intro = QLabel(tr("Choose your language and theme"))
        intro.setStyleSheet("font-size: 14px; font-weight: 600;")
        layout.addWidget(intro)

        form = QFormLayout()
        self.lang_combo = QComboBox()
        self.lang_combo.addItem("English", "en")
        self.lang_combo.addItem("Русский", "ru")
        index = self.lang_combo.findData(settings.get("language", "en"))
        self.lang_combo.setCurrentIndex(max(index, 0))
        form.addRow(tr("Interface language"), self.lang_combo)

        self.theme_combo = QComboBox()
        for label, value in (
            (tr("Dark"), "dark"),
            (tr("Light"), "light"),
            (tr("System"), "system"),
        ):
            self.theme_combo.addItem(label, value)
        index = self.theme_combo.findData(settings.get("theme", "dark"))
        self.theme_combo.setCurrentIndex(max(index, 0))
        form.addRow(tr("Theme"), self.theme_combo)

        self.iface_combo = QComboBox()
        _fill_interface_combo(self.iface_combo)
        form.addRow(tr("Network interface"), self.iface_combo)
        layout.addLayout(form)

        start = QPushButton(tr("Get started"))
        start.clicked.connect(self.accept)
        layout.addWidget(start)

    def accept(self) -> None:
        settings.update(
            {
                "language": self.lang_combo.currentData(),
                "theme": self.theme_combo.currentData(),
                "interface": self.iface_combo.currentData() or "",
                "first_run_done": True,
            }
        )
        super().accept()
