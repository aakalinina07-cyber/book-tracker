import json
import os

def load_books():
    if not os.path.exists("books.json"):
        return []
    try:
        with open("books.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_books(books):
    with open("books.json", "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=4)

def add_book():
    books = load_books()
    print("\n--- Добавление книги ---")
    author = input("Введите автора: ").strip()
    title = input("Введите название: ").strip()
    
    # Проверка на дубликаты (Требование Шага 8)
    for book in books:
        if book["author"].lower() == author.lower() and book["title"].lower() == title.lower():
            print("Ошибка: Такая книга уже есть в списке!")
            return

    # Валидация оценки (1-5)
    while True:
        try:
            rating = int(input("Введите оценку (от 1 до 5): "))
            if 1 <= rating <= 5:
                break
            print("Оценка должна быть целым числом от 1 до 5.")
        except ValueError:
            print("Некорректный ввод. Введите число.")
            
    date_read = input("Введите дату прочтения (например, ГГГГ-ММ-ДД): ").strip()
    
    new_book = {
        "author": author,
        "title": title,
        "rating": rating,
        "date_read": date_read
    }
    books.append(new_book)
    save_books(books)
    print("Книга успешно добавлена!")

def main():
    while True:
        print("\n=== Меню ===")
        print("1. Добавить книгу")
        print("6. Выход")
        choice = input("Выберите пункт меню: ").strip()
        
        if choice == "1":
            add_book()
        elif choice == "6":
            print("Выход из программы.")
            break
        else:
            print("Данный функционал доступен в других ветках или выбран неверный пункт.")

if __name__ == "__main__":
    main()
