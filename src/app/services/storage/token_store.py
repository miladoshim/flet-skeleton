import flet_secure_storage as fss


class TokenStore:
    KEY_ACCESS = "flet_skeleton.access_token"
    KEY_REFRESH = "flet_skeleton.refresh_token"

    def __init__(self) -> None:
        self._storage = fss.SecureStorage()

    async def save(self, access: str, refresh: str | None = None) -> None:
        await self._storage.set(self.KEY_ACCESS, access)
        if refresh is not None:
            await self._storage.set(self.KEY_REFRESH, refresh)

    async def load_access(self) -> str | None:
        return await self._storage.get(self.KEY_ACCESS)

    async def load_refresh(self) -> str | None:
        return await self._storage.get(self.KEY_REFRESH)

    async def clear(self) -> None:
        await self._storage.remove(self.KEY_ACCESS)
        await self._storage.remove(self.KEY_REFRESH)