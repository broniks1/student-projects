
import csv


# Задание 1. Чтение данных из CSV-файла
def get_books(filename):
    with open(filename, encoding="utf-8") as file:
        data = csv.reader(file, delimiter="|")
        next(data)

        return list(map(
            lambda row: [
                row[0],
                row[1],
                row[2],
                int(row[3]),
                float(row[4])
            ],
            data
        ))


# Задание 2. Поиск книг по названию
def filtered_books(books, word):
    return list(map(
        lambda book: [
            book[0],
            book[1] + ", " + book[2],
            book[3],
            book[4]
        ],
        filter(
            lambda book: word.lower() in book[1].lower(),
            books
        )
    ))


# Задание 3. Расчёт общей стоимости книг
def books_cost(books):
    return list(map(
        lambda book: (book[0], book[2] * book[3]),
        books
    ))


# Основная часть программы
books = get_books("books.csv")

print("=" * 60)
print("ЗАДАНИЕ 1. СПИСОК ВСЕХ КНИГ")
print("=" * 60)
print(*books, sep="\n")

python_books = filtered_books(books, "python")

print("\n" + "=" * 60)
print("ЗАДАНИЕ 2. КНИГИ ПО ЗАПРОСУ PYTHON")
print("=" * 60)
print(*python_books, sep="\n")

print("\n" + "=" * 60)
print("ЗАДАНИЕ 3. СТОИМОСТЬ КАЖДОЙ КНИГИ")
print("=" * 60)
print(*books_cost(python_books), sep="\n")

print("\nРабота программы завершена!")
