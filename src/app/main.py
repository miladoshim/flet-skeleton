import flet as ft

from app.core.config import settings
from app.core.logger import logger
from app.core.theme import COLORS, create_theme, create_dark_theme
from app.core.routing import AppRouter


def main(page: ft.Page):
    page.title = settings.APP_NAME
    page.rtl = True
    page.padding = 0

    page.fonts = {
        "Vazirmatn": "/assets/fonts/Vazirmatn-Regular.ttf",
    }

    page.theme = create_theme()
    page.dark_theme = create_dark_theme()
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = COLORS["background"]

    page.render_views(AppRouter)

    logger.info("Application started")


if __name__ == "__main__":
    ft.run(main, assets_dir="../assets")