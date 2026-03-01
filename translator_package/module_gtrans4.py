import asyncio
from googletrans import Translator, LANGUAGES

translator = Translator()

async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        result = await translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {e}"

async def LangDetect(text: str, set: str = "all") -> str:
    try:
        result = await translator.detect(text)

        if set == "lang":
            return result.lang
        elif set == "confidence":
            return str(result.confidence)
        return f"lang={result.lang}, confidence={result.confidence}"

    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    for code, name in LANGUAGES.items():
        if lang.lower() == name.lower():
            return code
        if lang.lower() == code.lower():
            return name
    return "Error: Language not found"

async def LanguageList(out="screen", text=None) -> str:
    try:
        header = f"{'N':<3}{'Language':<20}{'ISO-639':<10}"
        if text:
            header += "Text"

        rows = []

        for i, (code, name) in enumerate(list(LANGUAGES.items())[:30], 1):
            translated = ""
            if text:
                try:
                    result = await translator.translate(text, dest=code)
                    translated = result.text
                    await asyncio.sleep(0.2)
                except:
                    translated = "Error"
            rows.append((i, name.title(), code, translated))

        if out == "screen":
            print(header)
            print("-" * 80)
            for r in rows:
                print(f"{r[0]:<3}{r[1]:<20}{r[2]:<10}{r[3]}")
        else:
            with open("languages.txt", "w", encoding="utf-8") as f:
                f.write(header + "\n")
                for r in rows:
                    f.write(f"{r}\n")

        return "Ok"

    except Exception as e:
        return f"Error: {e}"