from connect import get_connection

def add_extra_phone(name, phone, p_type):
    conn = get_connection()
    cur = conn.cursor()
    # Вызов процедуры, которую ты сохранила в pgAdmin
    cur.execute("CALL add_phone(%s, %s, %s)", (name, phone, p_type))
    conn.commit()
    cur.close()
    conn.close()
    print(f"Дополнительный номер для {name} добавлен.")

def move_contact_to_group(name, group_name):
    conn = get_connection()
    cur = conn.cursor()
    # Вызов процедуры смены группы
    cur.execute("CALL move_to_group(%s, %s)", (name, group_name))
    conn.commit()
    cur.close()
    conn.close()
    print(f"Контакт {name} теперь в группе {group_name}.")