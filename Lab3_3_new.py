from timeit import timeit


def search_time(n = 10000):
    global l, s, NUMBER

    l = list(range(n))
    s = set(l)

    print(f"Размер {n}:")
    print(f"Время списка, значение есть:\t{timeit(lambda: n - 1 in l, number=NUMBER)}")
    print(f"Время списка, значения нету:\t{timeit(lambda: -1 in l, number=NUMBER)}")
    print(f"Время множества, значение есть:\t{timeit(lambda: n - 1 in s, number=NUMBER)}")
    print(f"Время множества, значения нету:\t{timeit(lambda: -1 in s, number=NUMBER)}\n")


NUMBER = 100

l = []
s = set()

search_time(10000)
search_time(100000)
search_time(1000000)

# При увеличении длины списка в 10 раз время поиска тоже увеличивается примерно в 10 раз.
# Тоесть рост времени поиска в списке является линейным.
# Время поиска в множестве же почти не меняется.
# Разница в поисках с существующим значением и несуществующим небольшая.