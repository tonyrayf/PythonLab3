import sys

d = {"carrot": "orange", "apple": "green", "banana": "yellow", "tomato": "red"}

print(f"d['apple'] = {d["apple"]}")

l = list(d)
t = tuple(d)
s = set(d)

print(f"Размер списка\t\t-\t{sys.getsizeof(l)}")
print(f"Размер кортежа\t\t-\t{sys.getsizeof(t)}")
print(f"Размер множества\t-\t{sys.getsizeof(s)}")
print(f"Размер словаря\t\t-\t{sys.getsizeof(d)}")

# Размер коллекций через getsizeof не учитывает размер элементов внутри (считаются только ссылки).
# Словарь удобен для поиска по id, так как находит значение мгновенно за O(1).