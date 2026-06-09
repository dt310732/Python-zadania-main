def raty_malejace(kwota, oprocentowanie, liczba_okresow, wakacje):
    assert isinstance(kwota, (int, float)) and kwota > 0, "Kwota musi być dodatnią liczbą"
    assert isinstance(oprocentowanie, (int, float)) and oprocentowanie >= 0, "Oprocentowanie musi być liczbą >= 0"
    assert isinstance(liczba_okresow, int) and liczba_okresow > 0, "Liczba okresów musi być dodatnią liczbą całkowitą"
    assert isinstance(wakacje, int), "Wakacje muszą być liczbą całkowitą"
    assert wakacje >= 0, "Wakacje nie mogą być ujemne"
    assert wakacje < liczba_okresow, "Wakacje muszą być mniejsze niż liczba okresów"

    oprocentowanie = oprocentowanie / 100
    pozostaly_kapital = kwota
    liczba_rat_kapitalowych = liczba_okresow - wakacje
    czesc_kapitalowa = kwota / liczba_rat_kapitalowych
    raty = []

    for miesiac in range(1, liczba_okresow + 1):
        odsetki = pozostaly_kapital * oprocentowanie

        if miesiac <= wakacje:
            rata = odsetki
        else:
            rata = czesc_kapitalowa + odsetki
            pozostaly_kapital -= czesc_kapitalowa

        raty.append(round(rata, 2))

    return raty


print(raty_malejace(12000, 5, 12, 11))