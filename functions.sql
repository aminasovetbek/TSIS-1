from connect import get_connection

def smart_search(query):
    conn = get_connection()
    cur = conn.cursor()
    # Вызов функции поиска
    cur.execute("SELECT * FROM search_contacts_extended(%s)", (query,))
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results

def get_paginated_list(page, limit=5):
    conn = get_connection()
    cur = conn.cursor()
    offset = (page - 1) * limit
    # Обычный SQL запрос для страниц
    cur.execute("SELECT first_name, last_name, email FROM phonebook LIMIT %s OFFSET %s", (limit, offset))
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results