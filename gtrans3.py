from translator_package import module_gtrans3 as tr

def main():
    print("=== Демонстрація googletrans 3.1.0a0 ===\n")

    # Переклад тексту
    text_uk = "Добрий день"
    print(f"Переклад '{text_uk}' на англійську:")
    print(tr.TransLate(text_uk, scr="uk", dest="en"), "\n")

    # Визначення мови
    text_en = "Hello world"
    print(f"Визначення мови тексту '{text_en}':")
    print(tr.LangDetect(text_en), "\n")

    # Код або назва мови
    print("Перевірка CodeLang:")
    print(tr.CodeLang("uk"), tr.CodeLang("en"), tr.CodeLang("french"), "\n")

    # Таблиця мов
    print("Вивід таблиці мов (перші 30):")
    tr.LanguageList("screen", text="Добрий день")

if __name__ == "__main__":
    main()