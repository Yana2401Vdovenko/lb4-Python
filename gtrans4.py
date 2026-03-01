import asyncio
from translator_package import module_gtrans4 as tr

async def main():
    print(await tr.TransLate("Добрий день", "uk", "en"))
    print(await tr.LangDetect("Hello world"))
    print(tr.CodeLang("english"))
    print(await tr.LanguageList("screen", "Добрий день"))

if __name__ == "__main__":
    asyncio.run(main())