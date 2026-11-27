"""Central theme engine for NetLens.

All colours come from here: the Qt stylesheet, the inline widget styles and
the WebEngine graph palette.  The accent stays red in both themes (a deeper
red on light backgrounds to keep contrast).
"""
from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Theme:
    name: str
    bg: str
    surface: str
    surface_alt: str
    sidebar: str
    border: str
    border_strong: str
    grid: str
    text: str
    text_dim: str
    text_muted: str
    text_faint: str
    disabled: str
    accent: str
    accent_hover: str
    accent_bg: str
    accent_soft: str
    danger: str
    warning: str
    selection: str
    shadow: str


DARK = Theme(
    name="dark",
    bg="#0d0d0d",
    surface="#111111",
    surface_alt="#0a0a0a",
    sidebar="#080808",
    border="#1a1a1a",
    border_strong="#333333",
    grid="#1e1e1e",
    text="#e0e0e0",
    text_dim="#aaaaaa",
    text_muted="#666666",
    text_faint="#444444",
    disabled="#333333",
    accent="#ff4d5f",
    accent_hover="#ff334d",
    accent_bg="#3d141c",
    accent_soft="#ff4d5f22",
    danger="#ff4444",
    warning="#ffcc66",
    selection="#ff4d5f33",
    shadow="rgba(0, 0, 0, 0.6)",
)

LIGHT = Theme(
    name="light",
    bg="#f4f5f7",
    surface="#ffffff",
    surface_alt="#eceff3",
    sidebar="#e9ebef",
    border="#d7dae0",
    border_strong="#aeb4bd",
    grid="#e3e6ea",
    text="#1b1e23",
    text_dim="#4d5560",
    text_muted="#747c88",
    text_faint="#9aa1ab",
    disabled="#b8bec6",
    accent="#d9263f",
    accent_hover="#b71d33",
    accent_bg="#fde9ed",
    accent_soft="#d9263f22",
    danger="#c62828",
    warning="#a86a00",
    selection="#d9263f2b",
    shadow="rgba(15, 20, 30, 0.12)",
)

THEMES = {"dark": DARK, "light": LIGHT}


def system_theme_name() -> str:
    """Read the Windows 'AppsUseLightTheme' setting; fall back to dark."""
    try:
        import winreg

        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize",
        )
        value, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
        winreg.CloseKey(key)
        return "light" if int(value) == 1 else "dark"
    except Exception:
        return "dark"


def resolve_theme(mode: str | None) -> Theme:
    if mode == "system":
        mode = system_theme_name()
    return THEMES.get(mode or "dark", DARK)


def get_theme(settings=None) -> Theme:
    if settings is None:
        from core.settings import settings as _settings

        settings = _settings
    return resolve_theme(settings.get("theme", "dark"))


# ---------------------------------------------------------------------------
# Legacy inline-QSS remapping
# ---------------------------------------------------------------------------
# These are the old hard-coded hex values used throughout app.py.  Mapping
# them at runtime means the inline styles follow the active theme without a
# 200-line edit of every widget.  Semantic colours (TCP blue, CVE blue, ...)
# are intentionally not in this table.
_SLOT_MAP = {
    "#0d0d0d": "bg",
    "#0e0e0e": "surface",
    "#111111": "surface",
    "#0a0a0a": "surface_alt",
    "#080808": "sidebar",
    "#1a1a1a": "border",
    "#1e1e1e": "grid",
    "#222222": "border",
    "#252525": "border_strong",
    "#2e1a1a": "accent_bg",
    "#2a0d12": "accent_bg",
    "#3d141c": "accent_bg",
    "#333333": "disabled",
    "#444444": "text_faint",
    "#555555": "text_muted",
    "#666666": "text_muted",
    "#888888": "text_dim",
    "#aaaaaa": "text_dim",
    "#cccccc": "text",
    "#e0e0e0": "text",
    "#ff4d5f": "accent",
    "#ff334d": "accent_hover",
    "#ff2222": "danger",
    "#ff4444": "danger",
    "#ffcc66": "warning",
    "#ff9900": "warning",
    "#ffaa00": "warning",
    "#111": "surface",
    "#222": "border",
    "#333": "disabled",
    "#444": "text_faint",
    "#555": "text_muted",
    "#666": "text_muted",
    "#888": "text_dim",
    "#aaa": "text_dim",
    "#ccc": "text",
}

_HEX_RE = re.compile(r"#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})\b")


def _expand_hex(value: str) -> str:
    if len(value) == 3:
        return "#" + "".join(c * 2 for c in value.lower())
    if len(value) == 4:
        return "#" + "".join(c * 2 for c in value.lower())
    return "#" + value.lower()


def retheme_css(css: str, theme: Theme) -> str:
    """Rewrite legacy hex colours in an inline stylesheet for ``theme``."""

    def replace(match: re.Match[str]) -> str:
        raw = match.group(1)
        expanded = _expand_hex(raw)
        base = expanded[:7]
        slot = _SLOT_MAP.get(base)
        if slot is None:
            return match.group(0)
        color = getattr(theme, slot)
        if len(raw) in (4, 8):
            alpha = raw[6:] if len(raw) == 8 else raw[3:] * 2
            return color + alpha
        return color

    return _HEX_RE.sub(replace, css or "")


# ---------------------------------------------------------------------------
# Application-wide stylesheet
# ---------------------------------------------------------------------------
def build_stylesheet(theme: Theme, font_size: int = 13, density: str = "comfortable") -> str:
    pad_y, pad_x = (4, 12) if density == "compact" else (7, 18)
    cell_pad = 4 if density == "compact" else 7
    radius = 6

    return f"""
    QMainWindow, QWidget, QDialog {{
        background-color: {theme.bg};
        color: {theme.text};
        font-family: 'Segoe UI Variable Text', 'Segoe UI', 'Inter', sans-serif;
        font-size: {font_size}px;
    }}
    QToolTip {{
        background-color: {theme.surface};
        color: {theme.text};
        border: 1px solid {theme.border_strong};
        padding: 4px 8px;
    }}
    QPushButton {{
        background-color: {theme.surface};
        color: {theme.accent};
        border: 1px solid {theme.accent};
        border-radius: {radius}px;
        padding: {pad_y}px {pad_x}px;
        font-weight: 600;
    }}
    QPushButton:hover {{
        background-color: {theme.accent};
        color: {theme.bg};
    }}
    QPushButton:disabled {{
        color: {theme.disabled};
        border-color: {theme.disabled};
        background-color: transparent;
    }}
    QPushButton[flat="true"] {{
        background-color: transparent;
        border-color: transparent;
    }}
    QLineEdit, QSpinBox, QDoubleSpinBox {{
        background-color: {theme.surface};
        color: {theme.text};
        border: 1px solid {theme.border};
        border-radius: {radius}px;
        padding: {cell_pad}px 8px;
        selection-background-color: {theme.selection};
    }}
    QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
        border: 1px solid {theme.accent};
    }}
    QComboBox {{
        background-color: {theme.surface};
        color: {theme.text_dim};
        border: 1px solid {theme.border};
        border-radius: {radius}px;
        padding: {cell_pad}px 10px;
    }}
    QComboBox:hover {{ border-color: {theme.accent}; color: {theme.accent}; }}
    QComboBox QAbstractItemView {{
        background-color: {theme.surface};
        color: {theme.text};
        border: 1px solid {theme.border};
        selection-background-color: {theme.accent};
        selection-color: {theme.bg};
    }}
    QCheckBox, QRadioButton {{
        color: {theme.text_dim};
        spacing: 6px;
        padding: 2px;
    }}
    QCheckBox:hover {{ color: {theme.text}; }}
    QCheckBox::indicator, QRadioButton::indicator {{
        width: 14px;
        height: 14px;
        border: 1px solid {theme.border_strong};
        border-radius: 3px;
        background-color: {theme.surface};
    }}
    QCheckBox::indicator:checked {{
        background-color: {theme.accent};
        border-color: {theme.accent};
    }}
    QTableWidget, QTableView, QListWidget, QTreeWidget {{
        background-color: {theme.surface};
        alternate-background-color: {theme.surface_alt};
        gridline-color: {theme.grid};
        border: none;
        border-radius: {radius}px;
        selection-background-color: {theme.selection};
        selection-color: {theme.text};
    }}
    QTableWidget::item, QListWidget::item {{ padding: {cell_pad - 2}px 6px; }}
    QTableWidget::item:selected {{ background-color: {theme.selection}; color: {theme.accent}; }}
    QHeaderView::section {{
        background-color: {theme.surface_alt};
        color: {theme.accent};
        border: none;
        border-bottom: 1px solid {theme.accent};
        padding: {cell_pad}px;
        font-weight: 600;
    }}
    QTextEdit, QPlainTextEdit {{
        background-color: {theme.surface_alt};
        color: {theme.text};
        border: 1px solid {theme.border};
        border-radius: {radius}px;
        padding: 8px;
    }}
    QScrollArea {{ border: none; background-color: {theme.bg}; }}
    QScrollBar:vertical {{
        background: {theme.bg}; width: 10px; margin: 0;
    }}
    QScrollBar::handle:vertical {{
        background: {theme.border_strong}; border-radius: 5px; min-height: 24px;
    }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
    QSplitter::handle {{ background-color: {theme.border}; width: 1px; height: 1px; }}
    QProgressBar {{
        background-color: {theme.surface};
        border: 1px solid {theme.border};
        border-radius: {radius}px;
        text-align: center;
        color: {theme.accent};
        font-size: 10px;
    }}
    QProgressBar::chunk {{
        background-color: {theme.accent};
        border-radius: {radius}px;
    }}
    QStatusBar {{
        background-color: {theme.surface_alt};
        color: {theme.text_muted};
        font-size: 11px;
    }}
    QMenu {{
        background-color: {theme.surface};
        color: {theme.text};
        border: 1px solid {theme.border_strong};
        padding: 4px;
    }}
    QMenu::item {{ padding: 6px 18px; border-radius: 4px; }}
    QMenu::item:selected {{ background-color: {theme.accent}; color: {theme.bg}; }}
    QTabWidget::pane {{
        border: 1px solid {theme.border};
        border-radius: {radius}px;
        background-color: {theme.surface};
    }}
    QTabBar::tab {{
        background-color: {theme.surface_alt};
        color: {theme.text_dim};
        padding: 8px 16px;
        border: 1px solid {theme.border};
        border-bottom: none;
        border-top-left-radius: {radius}px;
        border-top-right-radius: {radius}px;
    }}
    QTabBar::tab:selected {{
        background-color: {theme.accent_bg};
        color: {theme.accent};
        border-color: {theme.accent};
    }}
    QDialogButtonBox QPushButton {{ min-width: 90px; }}
    QLabel#title_label {{
        color: {theme.accent};
        font-size: {font_size + 11}px;
        font-weight: 700;
        letter-spacing: 3px;
    }}
    QLabel#nav_label_active {{ color: {theme.accent}; font-weight: 600; }}
    QLabel#nav_label {{ color: {theme.text_dim}; }}
    QPushButton#nav_btn {{
        background-color: transparent;
        color: {theme.text_dim};
        border: none;
        border-radius: 8px;
        padding: 10px 12px;
        text-align: left;
    }}
    QPushButton#nav_btn:hover {{
        background-color: {theme.surface};
        color: {theme.text};
    }}
    QPushButton#nav_btn_active {{
        background-color: {theme.accent_bg};
        color: {theme.accent};
        border: 1px solid {theme.accent};
        border-radius: 8px;
        padding: 10px 12px;
        text-align: left;
        font-weight: 600;
    }}
    QLabel#toast {{
        background-color: {theme.surface};
        color: {theme.text};
        border: 1px solid {theme.accent};
        border-radius: 8px;
        padding: 10px 16px;
        font-size: 12px;
    }}
    """


def graph_palette(theme: Theme) -> dict[str, str]:
    """Colours pushed into graph.html via ``applyTheme()``."""
    if theme.name == "light":
        edge_client = "#c6ccd4"
        edge_backbone = "#2f9fc0"
        edge_uplink = "#9aa1ab"
    else:
        edge_client = "#1a1a1a"
        edge_backbone = "#00ccff2a"
        edge_uplink = "#222222"
    return {
        "bg": theme.bg,
        "surface": theme.surface,
        "border": theme.border,
        "borderStrong": theme.border_strong,
        "text": theme.text,
        "textDim": theme.text_dim,
        "textMuted": theme.text_muted,
        "textFaint": theme.text_faint,
        "accent": theme.accent,
        "accentSoft": theme.accent_soft,
        "accentBg": theme.accent_bg,
        "shadow": theme.shadow,
        "edgeClient": edge_client,
        "edgeBackbone": edge_backbone,
        "edgeUplink": edge_uplink,
    }
