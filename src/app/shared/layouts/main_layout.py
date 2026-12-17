import asyncio
import flet as ft


@ft.component
def MainLayout():
    page = ft.context.page
    view_path = ft.use_view_path()

    current_route = ft.use_route_location()
    previous_route, set_previous_route = ft.use_state(current_route)

    route_changed = previous_route != current_route
    direction = 1 if current_route.endswith("/settings") else -1
    content_offset = (
        ft.Offset(direction * 0.20, 0) if route_changed else ft.Offset(0, 0)
    )

    async def reset_route():
        await asyncio.sleep(0.05)
        set_previous_route(current_route)

    ft.use_effect(lambda: reset_route(), [current_route])

    selected_index = 1 if current_route.endswith("/settings") else 0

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
        route=view_path,
        can_pop=False,
        appbar=ft.AppBar(
            title=ft.Text("Flet Skeleton"),
            leading=ft.IconButton(icon=ft.Icons.MENU, on_click=open_drawer),
        ),
        drawer=drawer,
        navigation_bar=navigation_bar,
        padding=0,
        controls=[
            ft.Container(
                content=ft.use_route_outlet(),
                padding=20,
                expand=True,
            ),
        ],
    )