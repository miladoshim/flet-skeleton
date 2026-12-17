import flet as ft


@ft.component
def HomeView():
    return ft.Column(
        controls=[
            ft.Text("خانه", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("به اپلیکیشن خوش آمدید."),
        ],
        spacing=16,
    )