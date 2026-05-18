import niquests


class Parser:
    def __init__(self):
        self.base_url = 'https://likeapic.com'
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) \
            Chrome/144.0.0.0 YaBrowser/26.3.0.0 Safari/537.36',
            'Locale': 'ru',
        }
        self.timeout = 30
        self.client = niquests.AsyncSession(
            headers=self.headers,
            timeout=self.timeout
        )

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.client.close()

    async def _request(self, method: str, url: str) -> dict[str, str] | None:
        response = await self.client.request(method=method, url=url)
        return response.json()

    async def get_resolutions(self, w: str = '3440', h: str = '1440'):
        url = self.base_url + f'/api/res?w={w}&h={h}'
        return await self._request('GET', url=url)
