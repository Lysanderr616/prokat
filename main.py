
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime, date


root = tk.Tk()
root.title("Прокат автомобилей")
root.geometry("1100x750")
root.minsize(850, 600)
root.configure(bg="#4a0d12")

# Цвета
BG = "#4a0d12"
WHITE = "#ffffff"
BLUE = "#2563eb"
DARK = "#7f1d1d"



header = tk.Frame(root, bg=DARK, height=65)
header.pack(fill="x")

tk.Label(
    header,
    text="🚗 ПРОКАТ АВТОМОБИЛЕЙ",
    font=("Arial", 20, "bold"),
    fg="white",
    bg=DARK
).pack(pady=15)


main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True, padx=15, pady=10)

# Левая часть
left_frame = tk.Frame(main_frame, bg=BG)
left_frame.pack(side="left", fill="both", expand=True, padx=5)

# Правая часть
right_frame = tk.Frame(main_frame, bg=BG)
right_frame.pack(side="right", fill="both", expand=True, padx=5)



client_frame = tk.LabelFrame(
    left_frame,
    text="Данные клиента",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=10,
    pady=10
)
client_frame.pack(fill="x", pady=5)

def create_field(parent, label, row):
    tk.Label(
        parent,
        text=label,
        bg=WHITE,
        font=("Arial", 10)
    ).grid(row=row, column=0, sticky="w", pady=5)

    entry = tk.Entry(parent, font=("Arial", 10), width=27)
    entry.grid(row=row, column=1, pady=5, padx=5)

    return entry


name_entry = create_field(client_frame, "Ф. И. О.:", 0)
iin_entry = create_field(client_frame, "ИИН:", 1)
phone_entry = create_field(client_frame, "Телефон:", 2)
license_entry = create_field(client_frame, "Вод. удостоверение:", 3)
age_entry = create_field(client_frame, "Возраст:", 4)
experience_entry = create_field(client_frame, "Стаж вождения:", 5)



car_frame = tk.LabelFrame(
    left_frame,
    text="Выбор автомобиля",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=10,
    pady=10
)
car_frame.pack(fill="x", pady=5)

tk.Label(car_frame, text="Марка:", bg=WHITE).grid(row=0, column=0, sticky="w", pady=5)

brand_combo = ttk.Combobox(
    car_frame,
    values=["Toyota", "Hyundai", "Kia", "BMW", "Mercedes"],
    state="readonly",
    width=24
)
brand_combo.grid(row=0, column=1, pady=5)

tk.Label(car_frame, text="Модель:", bg=WHITE).grid(row=1, column=0, sticky="w", pady=5)

model_combo = ttk.Combobox(
    car_frame,
    state="readonly",
    width=24
)
model_combo.grid(row=1, column=1, pady=5)

models = {
    "Toyota": ["Camry", "Corolla"],
    "Hyundai": ["Sonata", "Elantra"],
    "Kia": ["K5", "Sportage"],
    "BMW": ["BMW 3", "BMW 5"],
    "Mercedes": ["E-Class", "C-Class"]
}


def update_models(event=None):
    brand = brand_combo.get()
    model_combo["values"] = models.get(brand, [])
    model_combo.set("")


brand_combo.bind("<<ComboboxSelected>>", update_models)

tk.Label(car_frame, text="Класс:", bg=WHITE).grid(row=2, column=0, sticky="w", pady=5)

class_combo = ttk.Combobox(
    car_frame,
    values=["Эконом", "Комфорт", "Бизнес", "Внедорожник"],
    state="readonly",
    width=24
)
class_combo.grid(row=2, column=1, pady=5)

tk.Label(car_frame, text="Коробка:", bg=WHITE).grid(row=3, column=0, sticky="w", pady=5)

transmission_combo = ttk.Combobox(
    car_frame,
    values=["Автомат", "Механика"],
    state="readonly",
    width=24
)
transmission_combo.grid(row=3, column=1, pady=5)


rental_frame = tk.LabelFrame(
    left_frame,
    text="Срок аренды",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=10,
    pady=10
)
rental_frame.pack(fill="x", pady=5)

tk.Label(rental_frame, text="Дата начала (ГГГГ-ММ-ДД):", bg=WHITE).pack(anchor="w")
start_entry = tk.Entry(rental_frame, font=("Arial", 10))
start_entry.pack(fill="x", pady=5)

tk.Label(rental_frame, text="Дата возврата (ГГГГ-ММ-ДД):", bg=WHITE).pack(anchor="w")
end_entry = tk.Entry(rental_frame, font=("Arial", 10))
end_entry.pack(fill="x", pady=5)

start_entry.insert(0, date.today().isoformat())
end_entry.insert(0, date.today().isoformat())



calculation_frame = tk.LabelFrame(
    right_frame,
    text="Расчёт стоимости",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=10,
    pady=10
)
calculation_frame.pack(fill="x", pady=5)

price_label = tk.Label(
    calculation_frame,
    text="Стоимость: 0 ₸",
    font=("Arial", 14, "bold"),
    fg=BLUE,
    bg=WHITE
)
price_label.pack(pady=10)



catalog_frame = tk.LabelFrame(
    right_frame,
    text="Каталог автомобилей",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=5,
    pady=5
)
catalog_frame.pack(fill="both", expand=True, pady=5)

columns = ("Марка", "Модель", "Госномер", "Год", "Цвет", "Цена", "Статус")

car_table = ttk.Treeview(
    catalog_frame,
    columns=columns,
    show="headings",
    height=12
)

for col in columns:
    car_table.heading(col, text=col)
    car_table.column(col, width=90, anchor="center")

car_table.pack(fill="both", expand=True)


root.mainloop()

import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime, date

# ==============================
# НАСТРОЙКИ ОКНА
# ==============================

root = tk.Tk()
root.title("Прокат автомобилей")
root.geometry("1100x750")
root.minsize(850, 600)
root.configure(bg="#4a0d12")

# Цвета
BG = "#4a0d12"
WHITE = "#ffffff"
BLUE = "#2563eb"
DARK = "#7f1d1d"

# ==============================
# ЗАГОЛОВОК
# ==============================

header = tk.Frame(root, bg=DARK, height=65)
header.pack(fill="x")

tk.Label(
    header,
    text="🚗 ПРОКАТ АВТОМОБИЛЕЙ",
    font=("Arial", 20, "bold"),
    fg="white",
    bg=DARK
).pack(pady=15)

# ==============================
# ОСНОВНОЙ КОНТЕЙНЕР
# ==============================

main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True, padx=15, pady=10)

# Левая часть
left_frame = tk.Frame(main_frame, bg=BG)
left_frame.pack(side="left", fill="both", expand=True, padx=5)

# Правая часть
right_frame = tk.Frame(main_frame, bg=BG)
right_frame.pack(side="right", fill="both", expand=True, padx=5)

# ==============================
# БЛОК КЛИЕНТА
# ==============================

client_frame = tk.LabelFrame(
    left_frame,
    text="Данные клиента",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=10,
    pady=10
)
client_frame.pack(fill="x", pady=5)

def create_field(parent, label, row):
    tk.Label(
        parent,
        text=label,
        bg=WHITE,
        font=("Arial", 10)
    ).grid(row=row, column=0, sticky="w", pady=5)

    entry = tk.Entry(parent, font=("Arial", 10), width=27)
    entry.grid(row=row, column=1, pady=5, padx=5)

    return entry


name_entry = create_field(client_frame, "Ф. И. О.:", 0)
iin_entry = create_field(client_frame, "ИИН:", 1)
phone_entry = create_field(client_frame, "Телефон:", 2)
license_entry = create_field(client_frame, "Вод. удостоверение:", 3)
age_entry = create_field(client_frame, "Возраст:", 4)
experience_entry = create_field(client_frame, "Стаж вождения:", 5)

# ==============================
# БЛОК АВТОМОБИЛЯ
# ==============================

car_frame = tk.LabelFrame(
    left_frame,
    text="Выбор автомобиля",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=10,
    pady=10
)
car_frame.pack(fill="x", pady=5)

tk.Label(car_frame, text="Марка:", bg=WHITE).grid(row=0, column=0, sticky="w", pady=5)

brand_combo = ttk.Combobox(
    car_frame,
    values=["Toyota", "Hyundai", "Kia", "BMW", "Mercedes"],
    state="readonly",
    width=24
)
brand_combo.grid(row=0, column=1, pady=5)

tk.Label(car_frame, text="Модель:", bg=WHITE).grid(row=1, column=0, sticky="w", pady=5)

model_combo = ttk.Combobox(
    car_frame,
    state="readonly",
    width=24
)
model_combo.grid(row=1, column=1, pady=5)

models = {
    "Toyota": ["Camry", "Corolla"],
    "Hyundai": ["Sonata", "Elantra"],
    "Kia": ["K5", "Sportage"],
    "BMW": ["BMW 3", "BMW 5"],
    "Mercedes": ["E-Class", "C-Class"]
}


def update_models(event=None):
    brand = brand_combo.get()
    model_combo["values"] = models.get(brand, [])
    model_combo.set("")


brand_combo.bind("<<ComboboxSelected>>", update_models)

tk.Label(car_frame, text="Класс:", bg=WHITE).grid(row=2, column=0, sticky="w", pady=5)

class_combo = ttk.Combobox(
    car_frame,
    values=["Эконом", "Комфорт", "Бизнес", "Внедорожник"],
    state="readonly",
    width=24
)
class_combo.grid(row=2, column=1, pady=5)

tk.Label(car_frame, text="Коробка:", bg=WHITE).grid(row=3, column=0, sticky="w", pady=5)

transmission_combo = ttk.Combobox(
    car_frame,
    values=["Автомат", "Механика"],
    state="readonly",
    width=24
)
transmission_combo.grid(row=3, column=1, pady=5)

# ==============================
# БЛОК АРЕНДЫ
# ==============================

rental_frame = tk.LabelFrame(
    left_frame,
    text="Срок аренды",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=10,
    pady=10
)
rental_frame.pack(fill="x", pady=5)

tk.Label(rental_frame, text="Дата начала (ГГГГ-ММ-ДД):", bg=WHITE).pack(anchor="w")
start_entry = tk.Entry(rental_frame, font=("Arial", 10))
start_entry.pack(fill="x", pady=5)

tk.Label(rental_frame, text="Дата возврата (ГГГГ-ММ-ДД):", bg=WHITE).pack(anchor="w")
end_entry = tk.Entry(rental_frame, font=("Arial", 10))
end_entry.pack(fill="x", pady=5)

start_entry.insert(0, date.today().isoformat())
end_entry.insert(0, date.today().isoformat())

# ==============================
# БЛОК РАСЧЁТА
# ==============================

calculation_frame = tk.LabelFrame(
    right_frame,
    text="Расчёт стоимости",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=10,
    pady=10
)
calculation_frame.pack(fill="x", pady=5)

price_label = tk.Label(
    calculation_frame,
    text="Стоимость: 0 ₸",
    font=("Arial", 14, "bold"),
    fg=BLUE,
    bg=WHITE
)
price_label.pack(pady=10)

# ==============================
# КАТАЛОГ АВТОМОБИЛЕЙ
# ==============================

catalog_frame = tk.LabelFrame(
    right_frame,
    text="Каталог автомобилей",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    padx=5,
    pady=5
)
catalog_frame.pack(fill="both", expand=True, pady=5)

columns = ("Марка", "Модель", "Госномер", "Год", "Цвет", "Цена", "Статус")

car_table = ttk.Treeview(
    catalog_frame,
    columns=columns,
    show="headings",
    height=12
)

for col in columns:
    car_table.heading(col, text=col)
    car_table.column(col, width=90, anchor="center")

car_table.pack(fill="both", expand=True)

# ==============================
# ЗАКРЫТИЕ ПРОГРАММЫ
# ==============================

root.mainloop()
