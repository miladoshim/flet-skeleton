import flet as ft
from dataclasses import dataclass, field

from app.core.config import settings
from app.services.api.client import ApiClient, ApiError
from app.services.storage.token_store import TokenStore


@ft.observable
@dataclass
class AppState:
    user_name: str = "مهمان"
    theme_mode: str = "light"
    access_token: str | None = None
    is_authenticated: bool = False
    _token_store: TokenStore = field(default_factory=TokenStore, repr=False)

    @property
    def api(self) -> ApiClient:
        """کلاینت API با توکن فعلی."""
        return ApiClient(settings.API_BASE_URL, token=self.access_token)

    async def restore_session(self) -> None:
        """توکن ذخیره‌شده را بارگذاری می‌کند (در startup صدا زده می‌شود)."""
        token = await self._token_store.load_access()
        if token:
            self.access_token = token
            self.is_authenticated = True

    async def login(self, username: str, password: str) -> None:
        """ورود با نام کاربری/رمز و ذخیره توکن."""
        client = ApiClient(settings.API_BASE_URL)
        data = await client.post(
            "/api/auth/login/",
            json={"username": username, "password": password},
        )
        self.access_token = data["access"]
        await self._token_store.save(data["access"], data.get("refresh"))
        self.is_authenticated = True
        self.user_name = username

    async def logout(self) -> None:
        """خروج و پاک کردن توکن."""
        self.access_token = None
        self.is_authenticated = False
        self.user_name = "مهمان"
        await self._token_store.clear()

    async def set_theme_mode(self, page: ft.Page, mode: str) -> None:
        """تم را عوض می‌کند و انتخاب کاربر را ذخیره می‌کند."""
        self.theme_mode = mode
        page.theme_mode = ft.ThemeMode.DARK if mode == "dark" else ft.ThemeMode.LIGHT
        prefs = ft.SharedPreferences()
        await prefs.set("theme_mode", mode)


AppContext = ft.create_context(AppState())
