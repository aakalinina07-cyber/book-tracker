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
    
    for book in books:
        if book["author"].lower() == author.lower() and book["title"].lower() == title.lower():
            print("Ошибка: Такая книга уже есть в списке!")
            return

    while True:
        try:
            rating = int(input("Введите оценку (от 1 до 5): "))
            if 1 <= rating <= 5:
                break
            print("Оценка должна быть целым числом от 1 до 5.")
        except ValueError:
            print("Некорректный ввод. Введите число.")
            
    date_read = input("Введите дату прочтения (ГГГГ-ММ-ДД): ").strip()
    
    new_book = {"author": author, "title": title, "rating": rating, "date_read": date_read}
    books.append(new_book)
    save_books(books)
    print("Книга успешно добавлена!")

def show_all_books():
    books = load_books()
    if not books:
        print("\nСписок книг пуст.")
        return
    print("\n--- Список всех книг ---")
    for idx, book in enumerate(books, 1):
        print(f"{idx}. {book['author']} — «{book['title']}» | Оценка: {book['rating']} | Дата: {book['date_read']}")

def show_average_rating():
    books = load_books()
    if not books:
        print("\nНет книг для расчета средней оценки.")
        return
    total = sum(book["rating"] for book in books)
    print(f"\nСредняя оценка всех книг: {total / len(books):.2f}")

def show_author_stats():
    books = load_books()
    if not books:
        print("\nНет данных для статистики.")
        return
    stats = {}
    for book in books:
        stats[book["author"]] = stats.get(book["author"], 0) + 1
    print("\n--- Статистика по авторам ---")
    for author, count in stats.items():
        print(f"Автор: {author} — прочитано книг: {count}")

def delete_book():
    books = load_books()
    if not books:
        print("\nСписок книг пуст.")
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
        print("Введите число.")

def main():
    while True:
        print("\n=== МЕНЮ ТРЕКЕРА КНИГ ===")
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Показать среднюю оценку")
        print("4. Статистика по авторам")
        print("5. Удалить книгу")
        print("6. Выход")
        
        choice = input("Выберите действие: ").strip()
        if choice == "1": add_book()
        elif choice == "2": show_all_books()
        elif choice == "3": show_average_rating()
        elif choice == "4": show_author_stats()
        elif choice == "5": delete_book()
        elif choice == "6":
            print("До свидания!")
            break
        else:
            print("Неверный ввод, попробуйте снова.")

if __name__ == "__main__":
    main()
