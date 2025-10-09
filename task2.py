import re


def get_names(file_name: str) -> list:
    """Очистка списка имен от лишних символов"""
    names = []
    with open("data/" + file_name, encoding="utf-8") as names_file:
        lines = names_file.readlines()
        # lines = names_file.read().split()
        for line in lines:
            new_line = ""
            for i in line:
                if i.isalpha():
                    new_line += i
            if new_line.isalpha():
                names.append(new_line)
        # file_names.write(names)
    return names


def is_cyrillic(name_item: str) -> bool:
    """ "Проверка языка"""
    return bool(re.search("[а-яА-Я]", name_item))


def get_cyr_name(names: list) -> list:
    """Создание списка русских имен"""
    names_cyr = []
    for name in names:
        if is_cyrillic(name):
            names_cyr.append(name)
    return names_cyr


def get_eng_name(names: list) -> list:
    """Создание списка имен на английском"""
    names_eng = []
    for name in names:
        if not is_cyrillic(name):
            names_eng.append(name)
    return names_eng


def save_to_file(file_name: str, data: str) -> None:
    """Сохранение данных в файл"""
    with open("data/" + file_name, "w", encoding="utf-8") as names_file:
        names_file.write(data)


if __name__ == "__main__":
    cleared_names = get_names("names.txt")
    # for i in cleared_names:
    #    print(i)
    # print(get_cyr_name(cleared_names))
    filtered_names = get_cyr_name(cleared_names)
    save_to_file("cyrillic_names.txt", "\n".join(filtered_names))

    filtered_names = get_eng_name(cleared_names)
    save_to_file("english_names.txt", "\n".join(filtered_names))
