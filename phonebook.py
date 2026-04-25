import psycopg2
import json
import csv
from connect import get_connection

# --- 1. Поиск (ИСПРАВЛЕННЫЕ ОТСТУПЫ) ---
def search_contacts():
    pattern = input("Введите имя, фамилию, почту или телефон: ")
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT * FROM search_contacts(%s)", (pattern,))
        rows = cur.fetchall()
        if not rows:
            print("Ничего не найдено.")
        else:
            # Сделали Email шире (<25), чтобы Группа не слипалась
            print(f"\n{'ID':<4} {'Имя':<15} {'Фамилия':<15} {'Email':<25} {'Группа':<10}")
            print("-" * 80)
            for row in rows:
                email = row[3] or '---'
                group = row[4] or '---'
                print(f"{row[0]:<4} {row[1]:<15} {row[2]:<15} {email:<25} {group:<10}")
    except Exception as e:
        print(f"Ошибка поиска: {e}")
    finally:
        cur.close()
        conn.close()

# --- 2. Добавление телефона (ТУТ ВСЁ ПРАВИЛЬНО С COMMIT) ---
def add_extra_phone():
    name = input("Имя контакта: ")
    phone = input("Новый телефон: ")
    p_type = input("Тип (home/work/mobile): ")
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("CALL add_phone(%s, %s, %s)", (name, phone, p_type))
        conn.commit()  # Это сохраняет Ажар в базе!
        print(f"Номер для {name} добавлен.")
    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        cur.close() # Добавил закрытие курсора для чистоты
        conn.close()

# --- 3. Просмотр по страницам ---
def paginated_view(page_size=5):
    page = 1
    conn = get_connection()
    try:
        while True:
            cur = conn.cursor()
            offset = (page - 1) * page_size
            cur.execute("SELECT id, first_name, last_name, phone FROM phonebook ORDER BY id LIMIT %s OFFSET %s", (page_size, offset))
            rows = cur.fetchall()
            
            if not rows and page > 1:
                print("Больше страниц нет.")
                page -= 1
                continue
            
            print(f"\n--- Страница {page} ---")
            for r in rows: 
                print(f"ID: {r[0]} | {r[1]} {r[2]} | Тел: {r[3]}")
            
            cmd = input("\n[n]ext (след), [p]rev (пред), [q]uit (выход): ").lower()
            if cmd == 'n': page += 1
            elif cmd == 'p': page = max(1, page - 1)
            elif cmd == 'q': break
            cur.close()
    finally:
        conn.close()

# --- 4. Экспорт в JSON ---
def export_to_json():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT first_name, last_name, email FROM phonebook")
        data = [{"first_name": r[0], "last_name": r[1], "email": r[2]} for r in cur.fetchall()]
        with open('contacts.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print("Экспорт завершен в contacts.json")
    finally:
        cur.close()
        conn.close()

# --- ГЛАВНОЕ МЕНЮ ---
def main():
    while True:
        print("\n=== PHONEBOOK MENU ===")
        print("1. Поиск")
        print("2. Добавить доп. телефон (или новый контакт через процедуру)")
        print("3. Просмотр по страницам")
        print("4. Экспорт в JSON")
        print("0. Выход")
        
        choice = input("Выбор: ")
        
        if choice == "1":
            search_contacts()
        elif choice == "2":
            add_extra_phone()
        elif choice == "3":
            paginated_view()
        elif choice == "4":
            export_to_json()
        elif choice == "0":
            print("Пока!")
            break

if __name__ == "__main__":
    main()