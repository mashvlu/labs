
def word_form(n):
    # подбираем слово под число: 1 запрос, 2 запроса, 5 запросов
    if n % 10 == 1 and n % 100 != 11:
        return "запрос"
    if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
        return "запроса"
    return "запросов"


ip_counts = {}       # IP = сколько запросов
status_counts = {}   # статус-код = сколько запросов
path_counts = {}     # путь = сколько запросов
total_requests = 0   # сколько записей обработали
total_size = 0       # сумма размеров ответов в байтах

with open("logs.txt", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line == "":
            continue
        #открываем файл и читаем его построчно, убираем пробелы и перенос строки, пустые строки пропускаем

        parts = line.split('"')
        if len(parts) < 3:
            continue
        #делим строку по кавычкам на три части

        request = parts[1].split()
        after = parts[2].split()
        if len(request) < 2 or len(after) < 2:
            continue
        #запрос и конец строки делим по пробелам, некорректные строки пропускаем

        ip = parts[0].split()[0]
        path = request[1]
        status = after[0]
        size = after[1]
        #извлекаем IP, путь, статус-код и размер ответа
        
        ip_counts[ip] = ip_counts.get(ip, 0) + 1
        status_counts[status] = status_counts.get(status, 0) + 1
        path_counts[path] = path_counts.get(path, 0) + 1
        total_requests += 1
        if size.isdigit():
            total_size += int(size)
        #увеличиваем счётчики IP, статуса и пути, считаем запись и добавляем размер ответа к общей сумме

if total_requests == 0:
    print("В логе нет ни одного запроса")
else:
    top_ips = sorted(ip_counts.items(), key=lambda item: item[1], reverse=True)[:5]
    statuses = sorted(status_counts.items(), key=lambda item: item[1], reverse=True)
    top_paths = sorted(path_counts.items(), key=lambda item: item[1], reverse=True)[:3]
    #сортируем счётчики по убыванию количества: топ 5 IP, все статус-коды, топ 3 пути 

    print("Топ 5 IP-адресов:")
    for ip, count in top_ips:
        percent = count / total_requests * 100
        print(f"{ip} — {count} {word_form(count)} ({percent:.1f}%)")

    print("Статус-коды:")
    for status, count in statuses:
        percent = count / total_requests * 100
        print(f"{status} — {count} {word_form(count)} ({percent:.1f}%)")

    print("Самые популярные пути:")
    for path, count in top_paths:
        print(f"{path} — {count} {word_form(count)}")

    print(f"Общий размер ответа: {total_size} байт")
    #выводим топ 5 IP и статус-коды с долей в процентах, топ 3 пути и общий размер ответа в байтах

    
