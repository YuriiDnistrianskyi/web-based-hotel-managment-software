# Web-Based Hotel Management Software

## Про проєкт

Цей репозиторій створений у межах курсової роботи з дисципліни **«Документування програмного забезпечення та шаблони проєктування»**.

**Web-Based Hotel Management Software** — це вебзастосунок для управління готелем, який забезпечує автоматизацію основних процесів роботи готелю: управління номерами, бронюваннями, клієнтами та додатковими послугами.

Проєкт розроблений із використанням Django та PostgreSQL. Під час розробки застосовуються принципи об'єктно-орієнтованого програмування та шаблони проєктування для забезпечення структурованості, розширюваності й підтримуваності програмного забезпечення.

## UML-діаграми

### Use Case Diagram

<!-- Додати Use Case Diagram -->
<img width="2814" height="4260" alt="UseCase діаграма" src="https://github.com/user-attachments/assets/f84ac2ba-754c-43b6-8722-a13a00b72108" />


### Class Diagram

<!-- Додати Class Diagram -->
<img width="6116" height="3876" alt="Діаграма класів" src="https://github.com/user-attachments/assets/5494e281-3e64-4a90-9849-6eb5478886bf" />


## Технології

- **Python**
- **Django 5.2**
- **PostgreSQL**
- **HTML / CSS / JavaScript**
- **Git**

## Встановлення та запуск

### 1. Клонування репозиторію

```bash
git clone https://github.com/YuriiDnistrianskyi/web-based-hotel-managment-software.git
```

Перейдіть до директорії проєкту:

```bash
cd web-based-hotel-managment-software
```

### 2. Створення віртуального середовища

Створіть віртуальне середовище Python:

```bash
python -m venv .venv
```

Активуйте його.

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Встановлення залежностей

Встановіть необхідні бібліотеки:

```bash
pip install -r requirements.txt
```

### 4. Налаштування змінних середовища

У кореневій директорії проєкту створіть файл `.env`.

Додайте до нього необхідні змінні середовища відповідно до конфігурації проєкту.

```env
# DataBase
DB_NAME=your_db_name
DB_USER=postgres
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your_email_host_user
EMAIL_HOST_PASSWORD=your_email_host_password
```

### 5. Налаштування бази даних

Створіть базу даних PostgreSQL та переконайтеся, що параметри підключення у файлі `.env` відповідають її конфігурації.

Застосуйте міграції:

```bash
python manage.py migrate
```

### 6. Створення тестових даних

За необхідності можна заповнити базу даних початковими тестовими даними за допомогою власної Django management-команди:

```bash
python manage.py create_test_data
```

Цей крок необов'язковий. Він потрібен для швидкого ознайомлення з функціональністю застосунку без ручного створення початкових записів.

### 7. Запуск сервера

Запустіть локальний сервер розробки:

```bash
python manage.py runserver
```

Після запуску застосунок буде доступний за адресою:

http://127.0.0.1:8000/

## Фонові задачі

У проєкті реалізовано фонову задачу для автоматичного оновлення статусів бронювань відповідно до дат заїзду та виїзду.

Задача перевіряє бронювання та виконує такі операції:

1. **Автоматичне скасування бронювання (Canceled).** Якщо бронювання має статус `Confirmed`, але дата заїзду (`check_in`) вже минула, бронювання автоматично скасовується.

2. **Автоматичне завершення бронювання (Completed).** Якщо бронювання має статус `InProgress`, але дата виїзду (`check_out`) вже минула, бронювання автоматично переводиться у статус завершеного.

Для визначення поточної дати використовується `django.utils.timezone.localdate()`, що враховує часовий пояс, налаштований у Django.

### Запуск

Фонова задача реалізована як власна Django Management Command.

Для її запуску виконайте:

```bash
python manage.py update_booking_statuses
```

Команду необхідно запускати регулярно за допомогою планувальника задач операційної системи, наприклад **cron** (Linux) або **Task Scheduler** (Windows).

### Результат виконання

Після завершення роботи команда виводить інформацію про кількість оновлених бронювань:

```text
2026-12-03: Booking statuses update
CANCELED: 2
COMPLETED: 3
```

## Структура проєкту

```text
web-based-hotel-managment-software/
│
├── apps/                       # Django-застосунки
├── core/                       # Спільна логіка проєкту
├── hotel_managment_software/   # Основні налаштування Django
├── static/                     # Статичні файли
├── templates/                  # HTML-шаблони
├── media/                      # Медіафайли
│
├── manage.py
├── requirements.txt
└── .env                        # Змінні середовища (створюється локально)
```

## Автор

**Yurii Dnistrianskyi**

GitHub: [YuriiDnistrianskyi](https://github.com/YuriiDnistrianskyi)
