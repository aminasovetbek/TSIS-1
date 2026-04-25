-- 1. Создаем таблицу групп (Task 3.1.4)
CREATE TABLE IF NOT EXISTS groups (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL
);

-- 2. Обновляем основную таблицу контактов (Task 3.1.2, 3.1.3, 3.1.4)
-- В задании таблица называется contacts, но если у тебя phonebook, используй это имя
ALTER TABLE phonebook 
ADD COLUMN IF NOT EXISTS email VARCHAR(100),
ADD COLUMN IF NOT EXISTS birthday DATE,
ADD COLUMN IF NOT EXISTS group_id INTEGER REFERENCES groups(id);

-- 3. Создаем таблицу для множества телефонов (Task 3.1.1)
CREATE TABLE IF NOT EXISTS phones (
    id SERIAL PRIMARY KEY,
    contact_id INTEGER REFERENCES phonebook(id) ON DELETE CASCADE,
    phone VARCHAR(20) NOT NULL,
    type VARCHAR(10) CHECK (type IN ('home', 'work', 'mobile'))
);

-- 4. Предварительное заполнение стандартных групп
INSERT INTO groups (name) 
VALUES ('Family'), ('Work'), ('Friend'), ('Other') 
ON CONFLICT (name) DO NOTHING;