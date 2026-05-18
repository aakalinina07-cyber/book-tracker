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
    avg = total / len(books)
    print(f"\nСредняя оценка всех книг: {avg:.2f}")

def show_author_stats():
    books = load_books()
    if not books:
        print("\nНет данных для статистики.")
        return
    stats = {}
    for book in books:
        author = book["author"]
        stats[author] = stats.get(author, 0) + 1
    print("\n--- Статистика по авторам ---")
    for author, count in stats.items():
        print(f"Автор: {author} — прочитано книг: {count}")

def main():
    while True:
        print("\n=== Меню ===")
        print("2. Показать все книги")
        print("3. Показать среднюю оценку")
        print("4. Статистика по авторам")
        print("6. Выход")
        choice = input("Выберите пункт меню: ").strip()
        
        if choice == "2":
            show_all_books()
        elif choice == "3":
            show_average_rating()
        elif choice == "4":
            show_author_stats()
        elif choice == "6":
            print("Выход.")
            break
        else:
            print("Функционал в разработке.")

if __name__ == "__main__":
    main()
