# Проект: Умный блокнот (Note Manager)
# Автор: Матвей
# Описание: Программа для создания и хранения заметок в текстовом файле.

import os

FILE_NAME = "my_notes.txt"

def show_menu():
    print("\n--- УМНЫЙ БЛОКНОТ ---")
    print("1. Посмотреть все заметки")
    print("2. Добавить новую заметку")
    print("3. Удалить все заметки")
    print("4. Выход")

def view_notes():
    if not os.path.exists(FILE_NAME):
        print("Заметок пока нет. Создай первую!")
        return
        
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        notes = file.readlines()
        
    if not notes:
        print("Файл пуст.")
    else:
        print("\nТвои заметки:")
        for i, note in enumerate(notes, 1):
            print(f"{i}. {note.strip()}")

def add_note():
    new_note = input("Введи текст заметки: ").strip()
    if not new_note:
        print("Заметка не может быть пустой.")
        return
        
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(new_note + "\n")
    print("Заметка успешно сохранена!")

def clear_notes():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            pass # Очищаем файл
        print("Все заметки удалены.")
    else:
        print("Заметок и так нет.")

print("Привет! Это твой личный блокнот.")

while True:
    show_menu()
    choice = input("Выбери действие (1-4): ")
    
    if choice == "1":
        view_notes()
    elif choice == "2":
        add_note()
    elif choice == "3":
        clear_notes()
    elif choice == "4":
        print("До встречи! Твои заметки сохранены.")
        break
    else:
        print("Нет такого пункта. Введи 1, 2, 3 или 4.")
