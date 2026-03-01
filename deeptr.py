from translator_package import module_deep as tr

# Тест перекладу
text_to_translate = "Добрий день"
source_lang = "uk"
target_lang = "fr"

translated_text = tr.TransLate(text_to_translate, source_lang, target_lang)
print(f"Original text: {text_to_translate}")
print(f"Translated ({source_lang} -> {target_lang}): {translated_text}")

# Тест визначення мови
text_for_detection = "Bonjour tout le monde"
detected_lang = tr.LangDetect(text_for_detection)
print(f"Text for detection: {text_for_detection}")
print(f"Detected language: {detected_lang}")

# Тест кодування мови
print(f"Code for 'French': {tr.CodeLang('French')}")
print(f"Name for code 'uk': {tr.CodeLang('uk')}")

# Приклад виведення списку мов
result = tr.LanguageList(out="screen", text="Привіт")
print(f"LanguageList result: {result}")