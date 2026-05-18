import asyncio
from parser import Parser


async def main():
    async with Parser() as parser:
        test = await parser.get_resolutions()  # добавлен await
        print(test)


if __name__ == "__main__":
    asyncio.run(main())
