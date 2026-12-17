import re
def count_words(text: str) -> int: #Подсчитываем количество слов в тексте
    return len(text.split())

text = input("Введите текст: ")
print(f"Количество слов: {count_words(text)}")

def count_words_clean(text: str) -> int: #Подсчитываеи слова и игнорируем пунктуацию
    words = re.findall(r'\b\w+\b', text)
    return len(words)

text = "Привет, мир! Как дела?"
print(f"Слов (с пунктуацией): {count_words(text)}")  # 4
print(f"Слов (без пунктуации): {count_words_clean(text)}")  # 4