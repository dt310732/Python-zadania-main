import random

liczby = [random.randint(-100, 100) for _ in range(10)]
def bubble_sort(lista):
    assert type(lista) is list, "Parametr musi być listą"
    assert all(type(x) is int for x in lista), "Wszystkie elementy musza byc liczbami calkowitymi"
    for i in range(len(lista)):
        for j in range(len(lista) - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    return lista

print(f'Przed sortowaniem: {liczby}')
sorted_liczby = bubble_sort(liczby)
print(f'Po sortowaniu: {sorted_liczby}')