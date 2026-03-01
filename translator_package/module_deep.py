from deep_translator import GoogleTranslator
from langdetect import detect
from googletrans import LANGUAGES

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang = detect(text)
        return lang
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    for code, name in LANGUAGES.items():
        if lang.lower() == name.lower():
            return code
        if lang.lower() == code.lower():
            return name
    return "Error"

def LanguageList(out="screen", text=None):
    print("Deep translator demo")
    return "Ok"