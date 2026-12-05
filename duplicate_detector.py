
import re
from collections import defaultdict

from rapidfuzz import fuzz


def normalize_text(value):
    """Нормализует текст."""

    value = str(value or "").lower()

    value = value.replace("ё", "е")

    value = re.sub(r"[^\w\s]", " ", value)

    value = re.sub(r"\s+", " ", value)

    return value.strip()


def normalize_phone(value):
    """Оставляет в телефоне только цифры."""

    digits = re.sub(r"\D", "", str(value or ""))

    if len(digits) == 11 and digits.startswith("8"):
        digits = "7" + digits[1:]

    return digits


def normalize_address(value):
    """Приводит адрес к единому формату."""

    address = normalize_text(value)

    address = re.sub(
        r"^(?:г|город)\s+",
        "",
        address
    )

    replacements = {
        "улица": "ул",
        "дом": "д",
        "корпус": "корп",
        "строение": "стр"
    }

    for old, new in replacements.items():

        address = re.sub(
            rf"\b{old}\b",
            new,
            address
        )

    return re.sub(r"\s+", " ", address).strip()

PROBLEM_GROUPS = {

    "авария водопроводной трубы": [
        "течет труба",
        "лопнула труба",
        "прорвало трубу",
        "протекает труба",
        "течь трубы"
    ],

    "неисправность лифта": [
        "не работает лифт",
        "сломался лифт",
        "лифт не работает"
    ],

    "отсутствие отопления": [
        "нет отопления",
        "отсутствует отопление",
        "холодные батареи"
    ]

}


def normalize_problem(value):
    """Определяет категорию проблемы."""

    problem = normalize_text(value)

    for category, phrases in PROBLEM_GROUPS.items():

        for phrase in phrases:

            if normalize_text(phrase) in problem:
                return category

    return problem

def citizen_keys(request):
    """Возвращает идентификаторы гражданина."""

    keys = []

    phone = normalize_phone(request["phone"])

    email = normalize_text(request["email"])

    if len(phone) >= 7:
        keys.append("phone:" + phone)

    if email:
        keys.append("email:" + email)

    # Если контактных данных нет,
    # используем ФИО.

    if not keys:

        fio = normalize_text(request["fio"])

        if fio:
            keys.append("fio:" + fio)

    return keys


def collect_groups(
    records,
    key_function,
    match_type,
    prefix,
    threshold=82
):
    """Находит группы обращений с общим признаком."""

    buckets = defaultdict(list)

    # Шаг 1. Объединяем заявки по общему признаку.

    for index, request in enumerate(records):

        keys = key_function(request)

        for key in keys:

            if key:
                buckets[key].append(index)

    

    candidates = set()

    for indexes in buckets.values():

        for position, first in enumerate(indexes):

            for second in indexes[position + 1:]:

                candidates.add((first, second))

    

    parent = list(range(len(records)))

    def find(x):

        if parent[x] != x:
            parent[x] = find(parent[x])

        return parent[x]

    def union(a, b):

        root_a = find(a)
        root_b = find(b)

        if root_a != root_b:
            parent[root_b] = root_a

    linked = set()

    

    for first, second in sorted(candidates):

        problem_1 = normalize_problem(
            records[first]["problem"]
        )

        problem_2 = normalize_problem(
            records[second]["problem"]
        )

        if not problem_1 or not problem_2:
            continue

        similarity = fuzz.token_set_ratio(
            problem_1,
            problem_2
        )

        if similarity >= threshold:

            union(first, second)

            linked.add(first)
            linked.add(second)

    

    components = defaultdict(list)

    for index in linked:

        components[find(index)].append(index)

    result = []

    sorted_groups = sorted(
        components.values(),
        key=lambda group: min(group)
    )

    for group_number, indexes in enumerate(
        sorted_groups,
        start=1
    ):

        group_id = f"{prefix}-{group_number:03d}"

        for index in indexes:

            request = records[index]

            contact = " / ".join(
                value for value in [
                    request["phone"],
                    request["email"]
                ]
                if value
            )

            result.append({

    "match_type": match_type,
    "group_id": group_id,
    "category": request.get("category", ""),
    "group_count": len(indexes),
    "fio": request["fio"],
    "contact": contact,
    "id": request["id"],
    "address": request["address"],
    "problem": request["problem"],
    "status": request["status"],
    "created_at": request["created_at"]

        })

    return result


def find_duplicates(records, mode="Все повторы"):
    """Запускает проверку по выбранному режиму."""

    results = []

    # Проверяем обращения по гражданину.

    if mode in ["Все повторы", "По гражданину"]:

        results.extend(
            collect_groups(
                records,
                citizen_keys,
                "По гражданину",
                "ГРЖ"
            )
        )

    # Проверяем обращения по адресу.

    if mode in ["Все повторы", "По адресу"]:

        results.extend(
            collect_groups(
                records,
                lambda request: [
                    normalize_address(request["address"])
                ] if normalize_address(request["address"]) else [],
                "По адресу",
                "АДР"
            )
        )

    return results


