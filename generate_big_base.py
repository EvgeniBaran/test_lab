import csv
import random
from faker import Faker

# Настраиваем генератор на русский язык
fake = Faker('ru_RU')

# 1. Фиксированный список проблемных объектов и адресов (для создания массовых дубликатов)
locations_and_problems = [
    {
        "address": "г. Москва, ул. Ленина, д. 14, под. 2",
        "category": "ЖКХ / Лифты",
        "text": "Регулярно застревает лифт между 3 и 4 этажами. Управляющая компания не реагирует на заявки, пассажиры сидят часами."
    },
    {
        "address": "г. Москва, пр-т Мира, д. 88",
        "category": "Дорожное хозяйство",
        "text": "Огромная яма на въезде во двор со стороны проспекта. Водители портят колеса, в дождь её полностью заливает водой."
    },
    {
        "address": "г. Смоленск, ул. Кирова, д. 5, корп. 1",
        "category": "Благоустройство",
        "text": "Единственная детская площадка завалена строительным мусором после ремонта теплосети. Торчит арматура, опасно для детей."
    },
    {
        "address": "г. Тверь, ул. Советская, д. 112",
        "category": "Отопление / ГВС",
        "text": "С начала отопительного сезона батареи в квартирах еле теплые. Температура в комнатах не поднимается выше 14 градусов."
    },
    {
        "address": "г. Новосибирск, ул. Чехова, д. 45",
        "category": "Экология / Мусор",
        "text": "Мусоровывозящая компания не приезжает уже вторую неделю. Контейнеры переполнены, крысы бегают около подъездов."
    }
]

# 2. Создаем пул постоянных жалобщиков (120 человек), у которых будут фиксированные контакты
citizens_pool = []
for _ in range(120):
    first_name = fake.first_name()
    last_name = fake.last_name()
    middle_name = fake.middle_name()
    fio = f"{last_name} {first_name} {middle_name}"
    
    # Генерируем красивый российский номер телефона
    phone = f"+7 (9{random.randint(10,99)}) {random.randint(100,999)}-{random.randint(10,99)}-{random.randint(10,99)}"
    # Почта на основе фамилии
    email = fake.ascii_free_email()
    
    citizens_pool.append({
        "fio": fio,
        "phone": phone,
        "email": email
    })

statuses = ['Новое', 'В работе', 'Рассмотрено', 'Исполнено', 'Отклонено']

# Создаем файл на 5000 записей
with open('citizens_complaints_5000.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    
    # Заголовки как в настоящих базах данных (Бэкенд / СУБД)
    writer.writerow(['ID', 'ФИО Гражданина', 'Телефон', 'Email', 'Адрес проблемы', 'Категория', 'Текст обращения', 'Статус ответа', 'Дата'])
    
    for i in range(1, 5001):
        # Определяем тип записи: жесткий дубликат (75% базы) или уникальное случайное обращение (25%)
        if random.random() < 0.75:
            # Выбираем случайного человека из пула (он будет жаловаться повторно)
            citizen = random.choice(citizens_pool)
            fio = citizen["fio"]
            phone = citizen["phone"]
            email = citizen["email"]
            
            # Выбираем одну из системных проблем (адрес и текст совпадут на 100%)
            prob_obj = random.choice(locations_and_problems)
            address = prob_obj["address"]
            category = prob_obj["category"]
            text = prob_obj["text"]
            
            # Если это дубликат, скорее всего статус "В работе" или "Новое" (так как проблему еще не решили)
            status = random.choice(['Новое', 'В работе', 'В работе', 'Отклонено'])
        else:
            # Создаем уникального гражданина
            first_name = fake.first_name()
            last_name = fake.last_name()
            fio = f"{last_name} {first_name} {fake.middle_name()}"
            phone = f"+7 (9{random.randint(10,99)}) {random.randint(100,999)}-{random.randint(10,99)}-{random.randint(10,99)}"
            email = fake.ascii_free_email()
            
            # Уникальный адрес и текст
            address = f"г. {fake.city()}, ул. {fake.street_name()}, д. {random.randint(1, 180)}"
            category = random.choice(['Освещение', 'Транспорт', 'ЖКХ / Кровля', 'Торговля'])
            text = f"Прошу разобраться в ситуации. {fake.sentence(nb_words=8)} Нарушаются права жильцов."
            status = random.choice(statuses)
            
        date = fake.date_between(start_date='-3y', end_date='today').strftime('%Y-%m-%d')
        
        writer.writerow([i, fio, phone, email, address, category, text, status, date])

print("Успешно! База данных на 5000 строк с дубликатами создана: 'citizens_complaints_5000.csv'")
