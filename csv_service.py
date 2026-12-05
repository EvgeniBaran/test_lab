
import csv
import io
import re




ALIASES = {
    "id": ["id", "id заявки", "номер заявки", "номер обращения"],
    "fio": ["fio", "фио", "заявитель"],
    "phone": ["phone", "телефон", "контактный телефон"],
    "email": ["email", "e-mail", "электронная почта"],
    "address": ["address", "адрес", "адрес объекта"],
    "category": ["category", "категория", "тип обращения"],
    "problem": [
        "problem", "описание", "описание обращения",
        "текст обращения", "содержание обращения"
    ],
    "status": ["status", "статус"],
    "created_at": ["created_at", "дата", "дата обращения"]
}



FIELD_ORDER = [
    "id",
    "fio",
    "phone",
    "email",
    "address",
    "category",
    "problem",
    "status",
    "created_at"
]


def normalize_header(value):

    value = str(value).lower().replace("ё", "е")

    return re.sub(r"[\W_]+", "", value)


def read_requests_csv(path):
    """
    Читает CSV с заголовками или без них.
    Поддерживает UTF-8 и Windows-1251.
    """

   

    with open(path, "rb") as file:
        raw_data = file.read()



    decoded = None

    for encoding in ["utf-8-sig", "cp1251"]:

        try:
            decoded = raw_data.decode(encoding)
            break

        except UnicodeDecodeError:
            continue

    if decoded is None:
        raise ValueError("Не удалось определить кодировку файла")

    

    try:

        dialect = csv.Sniffer().sniff(
            decoded[:8192],
            delimiters=";,\t"
        )

        delimiter = dialect.delimiter

    except csv.Error:

        delimiter = ";"

  
    reader = csv.reader(
        io.StringIO(decoded),
        delimiter=delimiter
    )

    rows = list(reader)


    rows = [
        row for row in rows
        if any(value.strip() for value in row)
    ]

    if not rows:
        raise ValueError("CSV-файл пустой")



    first_cell = normalize_header(rows[0][0])

    header_names = {
        normalize_header(name)
        for name in ALIASES["id"]
    }

    has_header = first_cell in header_names

    requests = []

    if has_header:



        headers = {
            normalize_header(name): index
            for index, name in enumerate(rows[0])
        }

        column_map = {}

        for field, variants in ALIASES.items():

            for variant in variants:

                key = normalize_header(variant)

                if key in headers:
                    column_map[field] = headers[key]
                    break

        required = ["id", "fio", "address", "problem"]

        missing = [
            field for field in required
            if field not in column_map
        ]

        if missing:
            raise ValueError(
                "Отсутствуют обязательные столбцы: "
                + ", ".join(missing)
            )

        data_rows = rows[1:]

        for row in data_rows:

            request = {}

            for field in FIELD_ORDER:

                index = column_map.get(field)

                value = ""

                if index is not None and index < len(row):
                    value = row[index]

                request[field] = value.strip()

            requests.append(request)

    else:


        for line_number, row in enumerate(rows, start=1):

            if len(row) != len(FIELD_ORDER):

                raise ValueError(
                    f"Ошибка в строке {line_number}: "
                    f"ожидалось 9 полей, найдено {len(row)}"
                )

            request = dict(zip(FIELD_ORDER, row))

            request = {
                key: str(value).strip()
                for key, value in request.items()
            }

            requests.append(request)

    if not requests:
        raise ValueError("В файле не найдено обращений")

    return requests
