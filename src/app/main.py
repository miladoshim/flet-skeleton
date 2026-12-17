import flet as ft

from app.core.config import settings
from app.core.logger import logger
from app.core.theme import create_theme, create_dark_theme
from app.core.routing import AppRouter
from app.state.app_state import AppState, AppContext


async def main(page: ft.Page):
    page.title = settings.APP_NAME
    page.rtl = True
    page.padding = 0

    page.fonts = {
        "Vazirmatn": "/assets/fonts/Vazirmatn-Regular.ttf",
    }

    page.theme = create_theme()
    page.dark_theme = create_dark_theme()

    prefs = ft.SharedPreferences()
    saved_theme = await prefs.get("theme_mode") or "light"
    saved_name = await prefs.get("user_name") or "مهمان"

    state = AppState(user_name=saved_name, theme_mode=saved_theme)
    await state.restore_session()
    
    page.theme_mode = (
        ft.ThemeMode.DARK if saved_theme == "dark" else ft.ThemeMode.LIGHT
    )

    @ft.component
    def Root():
        return AppContext(state, lambda: AppRouter())

    page.render_views(Root)

    logger.info("Application started")


if __name__ == "__main__":
    ft.run(main, assets_dir="../assets")