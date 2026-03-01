import asyncio
import json
import os
from translator_package import module_gtrans4 as tr

async def main():
    # Зчитування конфігурації
    with open("config.json", encoding="utf-8") as f:
        config = json.load(f)

    filename = config["file"]
    dest = config["dest"]
    output = config["output"]

    if not os.path.exists(filename):
        print("File not found")
        return

    with open(filename, encoding="utf-8") as f:
        text = f.read()

    # Виклики async функцій всередині одного loop
    detected_language = await tr.LangDetect(text, set="lang")
    translated = await tr.TransLate(text, "auto", dest)

    # Вивід інформації
    print(f"File: {filename}")
    print(f"Size: {os.path.getsize(filename)} bytes")
    print(f"Characters: {len(text)}")
    print(f"Words: {len(text.split())}")
    print(f"Sentences: {text.count('.') + text.count('!') + text.count('?')}")
    print(f"Detected language: {detected_language}")
    print("--------------------------------------------------")

    if output == "screen":
        print(f"Translated to {dest}:")
        print(translated)
    else:
        newfile = filename + "_" + dest + ".txt"
        with open(newfile, "w", encoding="utf-8") as f:
            f.write(translated)
        print("Ok")

# Запуск асинхронної функції
asyncio.run(main())