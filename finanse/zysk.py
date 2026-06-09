import random

def generuj_listy(ile_lat):
    zyski = [round(random.uniform(1, 100), 2) for _ in range(ile_lat)]
    inflacje = [round(random.uniform(1, 100), 2) for _ in range(ile_lat)]
    return zyski, inflacje

def prawdziwy_zysk(kwota, zyski, inflacje):
    assert isinstance(kwota, (int, float)) and kwota > 0, "Kwota musi być dodatnią liczbą"
    assert isinstance(zyski, list), "Zyski muszą być listą"
    assert isinstance(inflacje, list), "Inflacje muszą być listą"
    assert len(zyski) == len(inflacje), "Listy zysków i inflacji muszą mieć tę samą długość"
    assert all(isinstance(z, (int, float)) for z in zyski), "Każdy zysk musi być liczbą"
    assert all(isinstance(i, (int, float)) for i in inflacje), "Każda inflacja musi być liczbą"

    wartosc = kwota

    for zysk, inflacja in zip(zyski, inflacje):
        zysk_brutto = wartosc * (zysk / 100)
        zysk_netto = zysk_brutto * (1 - 0.19)
        wartosc = wartosc + zysk_netto
        wartosc = wartosc / (1 + inflacja / 100)

    return round(wartosc, 2)

zyski_lista, inflacje_lista = generuj_listy(10)
print(zyski_lista, inflacje_lista)
print(prawdziwy_zysk(10000, zyski_lista, inflacje_lista))