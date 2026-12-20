
import random
import time

# Базовая пузырьковая сортировка - сравнивает соседние элементы, меняет их местами и считает сравнения и обмены 
def bubble_sort(a):
    a = a.copy()
    n = len(a) #длина списка
    swap_count = 0 #счетчик обменов
    cmp_count = 0 #счетчик сравнения
    for i in range(n - 1): # номер прохода
        for j in range(n - 1 - i): #по парам соседей
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
    return a, cmp_count, swap_count #возвращаю три значения: отсортированный список и оба счётчика


# Модификация 1 - флаг раннего выхода - если за проход не было обменов, массив уже отсортирован, и сортировка завершается досрочно
def bubble_sort_flag(a):
    a = a.copy() #копия, чтобы не изменить исходный список
    n = len(a)
    cmp_count = 0
    swap_count = 0
    for i in range(n - 1):
        swapped = False #флаг "был обмен"
        for j in range(n - 1 - i):
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                swapped = True #если был хоть один обмен, флаг поднимается
        if not swapped: #за проход не было ни одного обмена
            break
    return a, cmp_count, swap_count


# Модификация 2 - граница последнего обмена - каждый следующий проход идет только до места последнего обмена, потому что правее все уже отсортировано
def bubble_sort_last_swap(a):
    a = a.copy()
    cmp_count = 0
    swap_count = 0
    end = len(a) - 1 #граница прохода
    while end > 0: #проходы пока граница больше 0
        last = 0 #позиция последнего обмена
        for j in range(end): #проход до границы
            cmp_count += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swap_count += 1
                last = j #позиция последнего обмена
        end = last #после прохода сдвиг границы
    return a, cmp_count, swap_count


def main():
    #Исходные данные (код из задания)
    random.seed(42)
    BASE = [random.randint(0, 9999) for _ in range(5000)]
    DATA = {
        "A_random": BASE,
        "B_sorted": sorted(BASE),
        "C_reverse": sorted(BASE, reverse=True),
        "D_nearly": None,
        "E_dups": [random.randint(0, 49) for _ in range(5000)],
    }
    D = sorted(BASE)
    for _ in range(50):
        i = random.randint(0, len(D) - 2)
        D[i], D[i + 1] = D[i + 1], D[i]
    DATA["D_nearly"] = D
    #генерируем пять наборов данных из задания (A–E) и складываем их в словарь DATA

    n = 5000
    print("ожидаемое число сравнений базовой версии: n(n-1)/2 =", n * (n - 1) // 2)
    print()

    versions = [("базовая", bubble_sort), ("флаг", bubble_sort_flag), ("граница", bubble_sort_last_swap)]
    #выводим ожидаемое число сравнений по формуле n(n − 1)/2 и собираем три версии сортировки в список versions
    #список пар название — функция, по которому цикл по очереди запускает все три версии сортировки

    print(f"{'набор':<10} {'версия':<8} {'сравнения':>10} {'обмены':>10} {'время':>9}  совпало с sorted") #шапка таблицы
    for name in DATA: #перебираем наборы
        for title, sort_f in versions: #перебираем три версии сортировки
            start = time.perf_counter() #время перед сортировкой
            result, cmp_count, swap_count = sort_f(DATA[name]) #вызываем текущую версию на текущем наборе
            t = time.perf_counter() - start #сколько шла сортировка
            ok = result == sorted(DATA[name]) #самопроверка
            print(f"{name:<10} {title:<8} {cmp_count:>10} {swap_count:>10} {t:>9.3f}  {ok}") #печатаем строку таблицы
        print()

main() #вызов main()
#запускаем каждую версию на каждом наборе, замеряем время, проверяем результат через sorted и печатаем таблицу
