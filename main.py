import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json

# Главное окно
root = tk.Tk()
root.title("Movie Library")

# Переменные
title_var = tk.StringVar()
genre_var = tk.StringVar()
year_var = tk.StringVar()
rating_var = tk.StringVar()

filter_genre_var = tk.StringVar()
filter_year_var = tk.StringVar()

movies = []

# Функции
def load_data():
    global movies
    try:
        with open('data.json', 'r', encoding='utf-8') as f:
            movies = json.load(f)
        update_table()
    except FileNotFoundError:
        movies = []

def save_data():
    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(movies, f, ensure_ascii=False, indent=4)

def validate_input():
    try:
        year = int(year_var.get())
    except ValueError:
        messagebox.showerror("Ошибка", "Год должен быть числом.")
        return False
    try:
        rating = float(rating_var.get())
        if not (0 <= rating <= 10):
            raise ValueError
    except ValueError:
        messagebox.showerror("Ошибка", "Рейтинг должен быть числом от 0 до 10.")
        return False
    return True

def add_movie():
    if not validate_input():
        return
    movie = {
        "title": title_var.get(),
        "genre": genre_var.get(),
        "year": int(year_var.get()),
        "rating": float(rating_var.get())
    }
    movies.append(movie)
    update_table()
    save_data()

def update_table(filtered=None):
    for row in tree.get_children():
        tree.delete(row)
    data = filtered if filtered is not None else movies
    for m in data:
        tree.insert('', 'end', values=(m["title"], m["genre"], m["year"], m["rating"]))

def filter_movies():
    genre_filter = filter_genre_var.get()
    year_filter = filter_year_var.get()
    filtered = movies
    if genre_filter:
        filtered = [m for m in filtered if m["genre"] == genre_filter]
    if year_filter:
        try:
            year_int = int(year_filter)
            filtered = [m for m in filtered if m["year"] == year_int]
        except ValueError:
            messagebox.showerror("Ошибка", "Год фильтра должен быть числом.")
            return
    update_table(filtered)

def clear_filters():
    filter_genre_var.set('')
    filter_year_var.set('')
    update_table()

# Интерфейс
# Поля для ввода
tk.Label(root, text="Название:").grid(row=0, column=0)
tk.Entry(root, textvariable=title_var).grid(row=0, column=1)

tk.Label(root, text="Жанр:").grid(row=1, column=0)
tk.Entry(root, textvariable=genre_var).grid(row=1, column=1)

tk.Label(root, text="Год выпуска:").grid(row=2, column=0)
tk.Entry(root, textvariable=year_var).grid(row=2, column=1)

tk.Label(root, text="Рейтинг (0-10):").grid(row=3, column=0)
tk.Entry(root, textvariable=rating_var).grid(row=3, column=1)

# Кнопка добавить
add_btn = tk.Button(root, text="Добавить фильм", command=add_movie)
add_btn.grid(row=4, column=0, columnspan=2, pady=5)

# Таблица
columns = ('title', 'genre', 'year', 'rating')
tree = ttk.Treeview(root, columns=columns, show='headings')
for col in columns:
    tree.heading(col, text=col.capitalize())
tree.grid(row=5, column=0, columnspan=2, pady=10)

# Фильтр
tk.Label(root, text="Фильтр по жанру:").grid(row=6, column=0)
tk.Entry(root, textvariable=filter_genre_var).grid(row=6, column=1)

tk.Label(root, text="Фильтр по году:").grid(row=7, column=0)
tk.Entry(root, textvariable=filter_year_var).grid(row=7, column=1)

filter_btn = tk.Button(root, text="Применить фильтр", command=filter_movies)
filter_btn.grid(row=8, column=0)
clear_btn = tk.Button(root, text="Очистить фильтры", command=clear_filters)
clear_btn.grid(row=8, column=1)

# Загрузка данных при запуске
load_data()

# Запуск цикла
root.mainloop()