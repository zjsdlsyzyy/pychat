"""pychat v2 的统一界面主题与小型显示工具（仅使用标准库）。"""
from __future__ import annotations

import sys
import tkinter as tk
from tkinter import ttk


def configure_console() -> None:
    """在 Windows 的 GBK 控制台下也能安全输出中文/emoji 日志。"""
    for stream in (sys.stdout, sys.stderr):
        try:
            if stream is not None and hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


configure_console()


COLORS = {
    "bg": "#F4F7FB",
    "surface": "#FFFFFF",
    "surface_alt": "#EEF3F8",
    "text": "#172033",
    "muted": "#64748B",
    "border": "#D8E1EC",
    "primary": "#2563EB",
    "primary_hover": "#1D4ED8",
    "success": "#15803D",
    "warning": "#C2410C",
    "danger": "#DC2626",
    "purple": "#7C3AED",
}
FONT_FAMILY = "Microsoft YaHei" if __import__("platform").system() == "Windows" else "TkDefaultFont"


def apply_theme(root: tk.Misc) -> ttk.Style:
    """应用一致的浅色主题；返回 ttk.Style 便于调用方继续定制。"""
    style = ttk.Style(root)
    if "clam" in style.theme_names():
        style.theme_use("clam")

    root.configure(bg=COLORS["bg"])
    root.option_add("*Frame.background", COLORS["bg"])
    root.option_add("*Label.background", COLORS["bg"])
    root.option_add("*Label.foreground", COLORS["text"])
    root.option_add("*LabelFrame.background", COLORS["bg"])
    root.option_add("*LabelFrame.foreground", COLORS["text"])
    root.option_add("*Listbox.background", COLORS["surface"])
    root.option_add("*Listbox.foreground", COLORS["text"])
    root.option_add("*Listbox.selectBackground", COLORS["primary"])
    root.option_add("*Listbox.selectForeground", "#FFFFFF")
    root.option_add("*Listbox.borderWidth", 0)
    root.option_add("*Listbox.highlightThickness", 1)
    root.option_add("*Listbox.highlightBackground", COLORS["border"])
    root.option_add("*Text.background", COLORS["surface"])
    root.option_add("*Text.foreground", COLORS["text"])
    root.option_add("*Text.insertBackground", COLORS["text"])
    root.option_add("*Entry.background", COLORS["surface"])
    root.option_add("*Entry.foreground", COLORS["text"])
    root.option_add("*Entry.insertBackground", COLORS["text"])
    root.option_add("*Menu.background", COLORS["surface"])
    root.option_add("*Menu.foreground", COLORS["text"])

    base_font = (FONT_FAMILY, 10)
    style.configure(".", font=base_font, background=COLORS["bg"], foreground=COLORS["text"])
    style.configure("TFrame", background=COLORS["bg"])
    style.configure("Surface.TFrame", background=COLORS["surface"])
    style.configure("TLabel", background=COLORS["bg"], foreground=COLORS["text"])
    style.configure("Surface.TLabel", background=COLORS["surface"], foreground=COLORS["text"])
    style.configure("Title.TLabel", font=(FONT_FAMILY, 20, "bold"), foreground=COLORS["text"])
    style.configure("Heading.TLabel", font=(FONT_FAMILY, 12, "bold"), foreground=COLORS["text"])
    style.configure("Muted.TLabel", foreground=COLORS["muted"])
    style.configure("SurfaceMuted.TLabel", background=COLORS["surface"], foreground=COLORS["muted"])
    style.configure("Success.TLabel", foreground=COLORS["success"])
    style.configure("Warning.TLabel", foreground=COLORS["warning"])
    style.configure("Danger.TLabel", foreground=COLORS["danger"])
    style.configure("TLabelframe", background=COLORS["bg"], bordercolor=COLORS["border"])
    style.configure("TLabelframe.Label", background=COLORS["bg"], foreground=COLORS["text"],
                    font=(FONT_FAMILY, 10, "bold"))
    style.configure("TNotebook", background=COLORS["bg"], borderwidth=0)
    style.configure("TNotebook.Tab", padding=(16, 8), font=base_font)
    style.map("TNotebook.Tab", background=[("selected", COLORS["surface"])],
              foreground=[("selected", COLORS["primary"])])
    style.configure("TEntry", fieldbackground=COLORS["surface"], foreground=COLORS["text"],
                    bordercolor=COLORS["border"], lightcolor=COLORS["border"],
                    darkcolor=COLORS["border"], padding=7)
    style.configure("TCombobox", fieldbackground=COLORS["surface"], background=COLORS["surface"],
                    foreground=COLORS["text"], padding=6)
    style.configure("TCheckbutton", background=COLORS["bg"], foreground=COLORS["text"])
    style.configure("TRadiobutton", background=COLORS["bg"], foreground=COLORS["text"])
    style.configure("TButton", padding=(12, 7), borderwidth=0, focusthickness=0,
                    background=COLORS["surface_alt"], foreground=COLORS["text"])
    style.map("TButton", background=[("active", COLORS["border"]), ("disabled", COLORS["surface_alt"])],
              foreground=[("disabled", COLORS["muted"])])
    for name, color, hover in (
        ("Primary", COLORS["primary"], COLORS["primary_hover"]),
        ("Success", COLORS["success"], "#166534"),
        ("Warning", COLORS["warning"], "#9A3412"),
        ("Danger", COLORS["danger"], "#B91C1C"),
        ("Purple", COLORS["purple"], "#6D28D9"),
    ):
        style.configure(f"{name}.TButton", background=color, foreground="#FFFFFF",
                        padding=(12, 7), borderwidth=0)
        style.map(f"{name}.TButton", background=[("active", hover), ("disabled", COLORS["border"])],
                  foreground=[("disabled", "#F8FAFC")])
    style.configure("Treeview", background=COLORS["surface"], fieldbackground=COLORS["surface"],
                    foreground=COLORS["text"], bordercolor=COLORS["border"], rowheight=28)
    style.configure("Treeview.Heading", background=COLORS["surface_alt"], foreground=COLORS["text"],
                    font=(FONT_FAMILY, 9, "bold"), padding=(8, 6))
    style.map("Treeview", background=[("selected", COLORS["primary"])],
              foreground=[("selected", "#FFFFFF")])
    style.configure("Horizontal.TProgressbar", background=COLORS["primary"],
                    troughcolor=COLORS["surface_alt"], borderwidth=0)
    return style


def button(parent: tk.Misc, text: str, command, kind: str = "", **kwargs) -> ttk.Button:
    style = f"{kind}.TButton" if kind else "TButton"
    return ttk.Button(parent, text=text, command=command, style=style, **kwargs)


def format_size(size: int | float) -> str:
    """将字节数转换为适合列表和提示框显示的文本。"""
    value = float(size)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(value) < 1024 or unit == "TB":
            return f"{value:.0f} {unit}" if unit == "B" else f"{value:.2f} {unit}"
        value /= 1024
    return f"{value:.2f} TB"
