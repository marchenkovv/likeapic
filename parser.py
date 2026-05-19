import os
import niquests


class Parser:
    def __init__(self, base_url: str = 'https://likeapic.com'):
        self.base_url = base_url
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

    @staticmethod
    async def get_category_list():
        category = [
            'people',
            'cars',
            'nature',
            'illustrations',
            'games',
            'animals',
            'city',
            'fantasy',
            'anime',
            'space',
            'abstraction',
            'technology',
            'celebrations',
            'sport',
            'movies',
            'food',
            'interior',
        ]
        return category

    @staticmethod
    async def get_colors_list(self):
        colors = [
            'red',
            'orange',
            'yellow',
            'green',
            'cyan',
            'blue',
            'purple',
            'pink',
            'brown',
            'gray',
            'black',
            'white',
        ]
        return colors

    @staticmethod
    async def get_resolutions_list():
        resolutions = {
            'Для ПК и ноутбуков': {
                '7680x4320': '8K обои',
                '7680x2160': 'Обои для двух мониторов 7680x2160',
                '5120x2880': '5K обои',
                '5120x2160': '5K2K UltraWide 21:9 обои',
                '5120x1440': 'UltraWide 32:9 обои',
                '3840x2160': '4K обои',
                '3840x1080': 'UltraWide 32:9 обои',
                '3440x1440': 'UltraWide 21:9 обои',
                '2560x1600': 'Обои для WQXGA экрана',
                '2560x1440': '2K обои',
                '2560x1080': 'UltraWide 21:9 обои',
                '2048x1152': 'Обои для QWXGA экрана',
                '1920x1200': 'Обои для WUXGA экрана',
                '1920x1080': 'Full HD обои',
                '1680x1050': 'Обои для WSXGA+ экрана',
                '1600x1200': 'Обои для UXGA экрана',
                '1600x900': 'Обои для wXGA++ экрана',
                '1536x1024': 'Обои для Microsoft Surface 12.4″',
                '1440x900': 'Обои для WSXGA экрана',
                '1366x768': 'Обои для ноутбука',
                '1280x1024': 'Обои для SXGA экрана',
                '1280x800': 'Обои для WXGA_1280 экрана',
                '1280x720': 'Обои для HDV 720p экрана',
                '1152x864': 'Обои для XGA+ экрана',
                '1024x768': 'Обои для XVGA экрана',
                '1024x600': 'Обои для WSVGA экрана'
            },
            'Для iPhone': {
                '1320x2868': 'Обои для iPhone 16 Pro Max/17 Pro Max',
                '1290x2796': 'Обои для iPhone 14 Pro Max/15 Pro Max',
                '1284x2778': 'Обои для iPhone 12 Pro Max/13 Pro Max/14 Plus',
                '1260x2736': 'Обои для iPhone Air',
                '1242x2688': 'Обои для iPhone XS/11 Pro Max',
                '1206x2622': 'Обои для iPhone 16 Pro/17/17 Pro',
                '1179x2556': 'Обои для iPhone 14 Pro/15 Pro',
                '1170x2532': 'Обои для iPhone 12 Pro/13 Pro/14',
                '1125x2436': 'Обои для iPhone X/XS/11 Pro',
                '1080x2340': 'Обои для iPhone 12 mini/13 mini',
                '1080x1920': 'Обои для iPhone 6/6S/7/8 Plus',
                '828x1792': 'Обои для iPhone 11/XR',
                '750x1334': 'Обои для iPhone 6/6S/7/8/SE2/SE3',
                '640x1136': 'Обои для iPhone 5/5S/5C/SE',
                '640x960': 'Обои для iPhone 4/4S'
            },
            'Для Android телефонов': {
                '1812x2176': 'Samsung Galaxy Z Fold4/Z Fold5/Z Fold6',
                '1768x2208': 'Обои для Samsung Galaxy Z Fold 2/3',
                '1644x3840': 'Обои для Sony Xperia',
                '1440x3200': 'Обои для Xiaomi 14 Ultra, Samsung Galaxy S20/S20 Ultra/S21 Ultra',
                '1440x3120': 'Обои для Samsung Galaxy S24/S24 Ultra/S25 Ultra/S25+',
                '1440x3088': 'Обои для Samsung Galaxy S22 Ultra/S23 Ultra',
                '1440x2960': 'Обои для Samsung Galaxy S8/S8+/Note 8/S9/S9+/Note 9',
                '1280x2772': 'Xiaomi 15T',
                '1220x2608': 'Wallpapers for Xiaomi 17/17 Pro',
                '1200x2670': 'Xiaomi 15',
                '1080x2640': 'Обои для Samsung Galaxy Z Flip6, Motorola Razr 2025',
                '1080x2520': 'Обои для Xiaomi/Sony',
                '1080x2460': 'Обои для TECNO/Infinix',
                '1080x2408': 'Обои для Samsung/Vivo/Realme',
                '1080x2400': 'Обои для Samsung/Xiaomi',
                '1080x2376': 'Обои для Honor/Huawei',
                '1080x2340': 'Обои для Samsung Galaxy S24/S25, Xiaomi, Sony Xperia',
                '1080x1920': 'Обои для Samsung, Honor, Sony',
                '720x1640': 'Обои для Lenovo, ZTE, Infinix',
                '720x1600': 'Обои для Samsung/Xiaomi',
                '720x1560': 'Обои для Nokia/ZTE/BQ',
                '720x1440': 'Обои для Blackview/ZTE',
                '720x1280': 'Обои для Samsung/LG',
                '540x960': 'Обои для Samsung, HTC, Sony',
                '480x854': 'Обои для LG/ASUS',
                '480x640': 'Обои для HTC/BlackBerry',
                '360x740': 'Обои для Samsung',
                '360x640': 'Обои для Nokia/Samsung'
            },
            'Для macOS': {
                '4480x2520': 'Обои для Apple iMac 24″',
                '4096x2304': 'Обои для Apple iMac 21.5″',
                '3456x2234': 'Обои для Apple MacBook Pro 16.2 M1-M5″',
                '3072x1920': 'Обои для Apple MacBook 16″',
                '3024x1964': 'Обои для Apple MacBook 14.2″',
                '2880x1800': 'Обои для Apple MacBook 15″',
                '2560x1664': 'Обои для MacBook Air 13″ M2-M5',
                '2408x1506': 'Обои для Apple MacBook Neo',
                '2304x1440': 'Обои для Apple MacBook 12″'
            },
            'Для iPad': {
                '2752x2752': 'Обои для iPad Pro 13″',
                '2732x2732': 'Обои для iPad Pro 12.9″',
                '2420x2420': 'Обои для iPad Pro 11″ 2024',
                '2388x2388': 'Обои для iPad Pro 11″',
                '2360x2360': 'Обои для iPad Air 10.9″',
                '2266x2266': 'Обои для iPad mini 8.3″',
                '2224x2224': 'Обои для iPad Pro 10.5″',
                '2160x2160': 'Обои для iPad 10.2″',
                '2048x2048': 'Обои для iPad Retina',
                '1024x1024': 'Обои для Apple iPad 1'
            },
            'Для Android планшетов': {
                '2800x2800': 'Обои для Samsung Galaxy Tab',
                '2560x2560': 'Обои для Samsung, Xiaomi',
                '2000x2000': 'Обои для Samsung/Xiaomi',
                '1920x1920': 'Обои для Samsung Galaxy Tab',
                '1340x1340': 'Обои для Samsung Galaxy Tab',
                '1280x1280': 'Обои для Lenovo, Huawei'
            }
        }
        return resolutions

    async def get_resolutions(self, w: str = '3440', h: str = '1440'):
        url = self.base_url + f'/api/res?w={w}&h={h}'
        return await self._request('GET', url=url)

    async def get_pictures(self, w: str = '3440', h: str = '1440', page: int = 1):
        url = self.base_url + f'/api/res-pics?w={w}&h={h}?page={page}'
        return await self._request(method='GET', url=url)

    async def get_category(self, w: str = '3440', h: str = '1440', category: str = 'anime', page: int = 1):
        url = self.base_url + f'/api/picsf?type=category&val={category}&page={page}'
        return await self._request(method='GET', url=url)

    async def download(self, save_dir, url):
        os.makedirs(save_dir, exist_ok=True)
        base_name = url.split('/')[-1]
        response = await self.client.request('GET', url=url)

        with open(os.path.join(save_dir, base_name), 'wb') as file:
            file.write(response.content)
