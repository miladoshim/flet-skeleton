
import flet as ft

from app.features.home.view import HomeView
from app.features.settings.view import SettingsView
from app.shared.layouts.main_layout import MainLayout


@ft.component
def AppRouter():
    return ft.Router(
        routes=[
            ft.Route(
                component=MainLayout,
                outlet=True,
                children=[
                    ft.Route(
                        index=True,
                        component=HomeView,
                    ),
                    ft.Route(
                        path="settings",
                        component=SettingsView,
                    ),
                ],
            ),
        ],
        manage_views=True,
    )
