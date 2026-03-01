# module_gtrans3.py
import sys
from googletrans import Translator, LANGUAGES

# Перевірка версії Python
if sys.version_info >= (3, 13):
    raise Exception("googletrans 3.1.0a0 не підтримує Python >= 3.13")

translator = Translator()

def TransLate(text: str, scr: str = 'auto', dest: str = 'en') -> str:
    """
    Переклад тексту на задану мову.
    """
    try:
        result = translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    """
    Визначення мови тексту.
    set = "lang" -> повертає тільки код мови
    set = "confidence" -> повертає тільки коефіцієнт довіри
    set = "all" -> повертає обидва
    """
    try:
        result = translator.detect(text)
        if set == "lang":
            return result.lang
        elif set == "confidence":
            return str(result.confidence)
        return f"lang={result.lang}, confidence={result.confidence}"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    """
    Повертає код мови, якщо введена назва, або назву мови, якщо введено код.
    """
    for code, name in LANGUAGES.items():
        if lang.lower() == name.lower():
            return code
        if lang.lower() == code.lower():
            return name
    return "Error: Language not found"

def LanguageList(out="screen", text=None) -> str:
    """
    Виводить таблицю мов і переклад тексту на них.
    out="screen" -> на екран
    out="file" -> в файл languages.txt
    """
    try:
        header = f"{'N':<3}{'Language':<20}{'ISO-639':<10}"
        if text:
            header += "Text"

        rows = []

        for i, (code, name) in enumerate(list(LANGUAGES.items())[:30], 1):
            translated = ""
            if text:
                try:
                    translated = translator.translate(text, dest=code).text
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