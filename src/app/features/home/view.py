import flet as ft

from app.state.app_state import AppContext
from app.services.api.client import ApiError


@ft.component
def HomeView():
    state = ft.use_context(AppContext)
    result, set_result = ft.use_state("")

    def on_name_change(e):
        state.user_name = e.control.value or "مهمان"

    async def test_api(e):
        try:
            data = await state.api.get("/api/health/")
            set_result(f"پاسخ: {data}")
        except ApiError as exc:
            set_result(f"خطا: {exc.detail}")

    return ft.Column(
        controls=[
            ft.Text("خانه", size=24, weight=ft.FontWeight.BOLD),
            ft.Text(f"کاربر: {state.user_name}"),
            ft.TextField(
                label="نام کاربر",
                value=state.user_name,
                on_change=on_name_change,
            ),
            ft.Button(
                content="تست API",
                on_click=test_api,
            ),
            ft.Text(result),
        ],
        spacing=16,
    )
