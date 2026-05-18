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

def delete_book():
    books = load_books()
    if not books:
        print("\nСписок книг пуст. Нечего удалять.")
        return
    
    print("\n--- Удаление книги ---")
    for idx, book in enumerate(books, 1):
        print(f"{idx}. {book['author']} — «{book['title']}»")
        
    try:
        choice = int(input("\nВведите номер книги для удаления: "))
        if 1 <= choice <= len(books):
            removed = books.pop(choice - 1)
            save_books(books)
            print(f"Книга «{removed['title']}» успешно удалена!")
        else:
            print("Неверный номер.")
    except ValueError:
        print("Введите корректное число.")

def main():
    while True:
        print("\n=== Меню ===")
        print("5. Удалить книгу")
        print("6. Выход")
        choice = input("Выберите пункт меню: ").strip()
        
        if choice == "5":
            delete_book()
        elif choice == "6":
            print("Выход.")
            break
        else:
            print("Функционал в разработке.")

if __name__ == "__main__":
    main()
