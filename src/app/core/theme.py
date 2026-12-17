import flet as ft

COLORS = {
    "primary": "#11243B",
    "secondary": "#14B8A6",
    "accent": "#3B82F6",
    "background": "#F1F5F9",
    "surface": "#FFFFFF",
    "text": "#1E293B",
    "text_secondary": "#64748B",
    "error": "#EF4444",
}


def create_theme() -> ft.Theme:
    return ft.Theme(
        color_scheme=ft.ColorScheme(
            primary=COLORS["primary"],
            secondary=COLORS["secondary"],
            surface=COLORS["surface"],
            error=COLORS["error"],
        ),
        font_family="Vazirmatn",
        use_material3=True,
        page_transitions=ft.PageTransitionsTheme(
            windows=ft.PageTransitionTheme.CUPERTINO,
            linux=ft.PageTransitionTheme.CUPERTINO,
            macos=ft.PageTransitionTheme.CUPERTINO,
        ),
    )


def create_dark_theme() -> ft.Theme:
    return ft.Theme(
        color_scheme=ft.ColorScheme(
            primary=COLORS["secondary"],
            surface="#121212",
        ),
        font_family="Vazirmatn",
        use_material3=True,
    )
