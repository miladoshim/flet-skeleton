
import flet as ft

from app.core.theme import COLORS


@ft.component
def MainLayout():
    page = ft.context.page

    selected_index = 1 if page.route.endswith("/settings") else 0

    async def open_drawer(e):
        await page.show_drawer()

    async def on_drawer_change(e):
        index = e.control.selected_index
        await page.close_drawer()
        page.navigate("/settings" if index == 1 else "/")

    def on_navigation_change(e):
        index = e.control.selected_index
        page.navigate("/settings" if index == 1 else "/")

    drawer = ft.NavigationDrawer(
        selected_index=selected_index,
        on_change=on_drawer_change,
        controls=[
            ft.Container(height=12),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.HOME_OUTLINED,
                selected_icon=ft.Icons.HOME,
                label="خانه",
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.SETTINGS_OUTLINED,
                selected_icon=ft.Icons.SETTINGS,
                label="تنظیمات",
            ),
        ],
    )

    navigation_bar = ft.NavigationBar(
        selected_index=selected_index,
        on_change=on_navigation_change,
        bgcolor=COLORS["surface"],
        destinations=[
            ft.NavigationBarDestination(
                icon=ft.Icons.HOME_OUTLINED,
                selected_icon=ft.Icons.HOME,
                label="خانه",
            ),
            ft.NavigationBarDestination(
                icon=ft.Icons.SETTINGS_OUTLINED,
                selected_icon=ft.Icons.SETTINGS,
                label="تنظیمات",
            ),
        ],
    )

    return ft.View(
        route="/",
        can_pop=False,
        appbar=ft.AppBar(
            title=ft.Text("Flet Skeleton"),
            leading=ft.IconButton(
                icon=ft.Icons.MENU,
                on_click=open_drawer,
            ),
            bgcolor=COLORS["surface"],
        ),
        drawer=drawer,
        navigation_bar=navigation_bar,
        bgcolor=COLORS["background"],
        padding=20,
        controls=[
            ft.Container(
                content=ft.use_route_outlet(),
                expand=True,
            ),
        ],
    )
