def sila_nabywcza(kwota, inflacje):
    assert isinstance(kwota, (int, float)) and kwota > 0, "Kwota musi być dodatnią liczbą"
    assert isinstance(inflacje, list), "Inflacje muszą być listą"
    assert all(isinstance(i, (int, float)) and i >= 0 for i in inflacje), "Inflacje muszą być liczbami >= 0"

    wartosc = kwota

    for inflacja in inflacje:
        wartosc = wartosc / (1 + inflacja / 100)

    return round(wartosc, 2)


print(sila_nabywcza(10000, [10, 5, 8]))