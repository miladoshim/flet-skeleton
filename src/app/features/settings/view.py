import flet as ft


@ft.component
def SettingsView():
    return ft.Column(
        controls=[
            ft.Text("تنظیمات", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("تنظیمات برنامه"),
        ],
        spacing=16,
    )