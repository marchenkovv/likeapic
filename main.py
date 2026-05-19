import asyncio
import os

from parser import Parser


async def main():
    async with Parser() as parser:
        w = '3440'
        h = '1440'

        anime = await parser.get_category(w=w, h=h, category='anime', page=1)

        for i in anime['data']:
            ids = i['id']
            name = i['name']
            download_link = f'{parser.base_url}/files/{ids}/{name}_{w}x{h}_likeapic.com.jpg'
            save_dir = os.path.expanduser('~/Изображения/wallpapers')
            await parser.download(save_dir, download_link)


if __name__ == "__main__":
    asyncio.run(main())
