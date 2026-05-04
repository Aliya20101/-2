import tkinter as tk
from tkinter import messagebox, ttk
import json
import os

DATA_FILE = 'books.json'

def load_books():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_books(books):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(books, f, ensure_ascii=False, indent=4)

def add_book():
    title = entry_title.get().strip()
    author = entry_author.get().strip()
    genre = entry_genre.get().strip()
    pages = entry_pages.get().strip()

    if not title or not author or not genre or not pages:
        messagebox.showerror("Ошибка", "Все поля должны быть заполнены!")
        return

    if not pages.isdigit():
        messagebox.showerror("Ошибка", "Количество страниц должно быть числом!")
        return

    book = {
        "title": title,
        "author": author,
        "genre": genre,
        "pages": int(pages)
    }
    books.append(book)
    save_books(books)
    update_listbox()
    clear_entries()

def clear_entries():
    entry_title.delete(0, tk.END)
    entry_author.delete(0, tk.END)
    entry_genre.delete(0, tk.END)
    entry_pages.delete(0, tk.END)

def update_listbox(filter_genre=None, min_pages=None):
    listbox.delete(0, tk.END)
    for book in books:
        if filter_genre and book["genre"].lower() != filter_genre.lower():
            continue
        if min_pages is not None and book["pages"] < min_pages:
            continue
        listbox.insert(tk.END, f"{book['title']} | {book['author']} | {book['genre']} | {book['pages']} стр.")

def on_filter():
    genre = entry_filter_genre.get().strip().lower()
    pages = entry_filter_pages.get().strip()
    min_pages = int(pages) if pages.isdigit() else None
    update_listbox(filter_genre=genre, min_pages=min_pages)

# --- Основное окно ---
root = tk.Tk()
root.title("Book Tracker")
root.geometry("800x600")

books = load_books()

# --- Ввод данных ---
frame_input = tk.LabelFrame(root, text="Добавить книгу")
frame_input.pack(pady=10, fill="x")

tk.Label(frame_input, text="Название:").grid(row=0, column=0, padx=5, pady=5)
entry_title = tk.Entry(frame_input, width=30)
entry_title.grid(row=0, column=1, padx=5, pady=5)

tk.## Пошаговая инструкция по созданию Book Tracker

Это подробное руководство поможет вам создать кроссплатформенное приложение для учёта прочитанных книг с графическим интерфейсом, фильтрацией, валидацией, сохранением в JSON и интеграцией с Git.

### 1. Подготовка окружения

1. Установите Python (рекомендуется версия 3.8+).
2. Установите необходимые библиотеки:
   ```bash
   pip install tkinter json
   ```
3. Убедитесь, что у вас установлен Git и настроен аккаунт на GitHub.

### 2. Структура проекта

Создайте папку проекта, например, `book_tracker`, и внутри неё:
- `book_tracker.py` — основной файл приложения.
- `books.json` — файл для хранения данных.
- `README.md` — описание проекта.

### 3. Реализация GUI и логики (Python + Tkinter)

Пример кода для `book_tracker.py`: