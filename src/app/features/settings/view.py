import flet as ft

from app.state.app_state import AppContext


@ft.component
def SettingsView():
    page = ft.context.page
    state = ft.use_context(AppContext)

    async def on_theme_change(e):
        new_mode = "dark" if e.control.value else "light"
        await state.set_theme_mode(page, new_mode)

    return ft.Column(
        controls=[
            ft.Text("تنظیمات", size=24, weight=ft.FontWeight.BOLD),
            ft.Switch(
                label="حالت تاریک",
                value=state.theme_mode == "dark",
                on_change=on_theme_change,
            ),
        ],
        spacing=16,
    )