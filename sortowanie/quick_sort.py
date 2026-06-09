import random
liczby = [random.randint(-100, 100) for _ in range(10)]

def check_valid(lista):
    assert type(lista) is list, "Parametr musi być listą"
    assert all(type(x) is int for x in lista), "Wszystkie elementy musza byc liczbami calkowitymi"

    return quick_sort(lista)

def quick_sort(lista):
    if len(lista) <= 1:
        return lista

    pivot = random.choice(lista)
    mniejsze = [x for x in lista if x < pivot]
    rowne = [x for x in lista if x == pivot]
    wieksze = [x for x in lista if x > pivot]

    return quick_sort(mniejsze) + rowne + quick_sort(wieksze)

print(f'Przed sortowaniem: {liczby}')
sorted_liczby = check_valid(liczby)
print(f'Po sortowaniu: {sorted_liczby}')