def lokata(kwota, oprocentowanie, miesiace, kapitalizacja):
    assert isinstance(kwota, (int, float)) and kwota > 0, "Kwota musi być dodatnia"
    assert isinstance(oprocentowanie, (int, float)) and oprocentowanie >= 0, "Oprocentowanie musi być >= 0"
    assert isinstance(miesiace, int) and miesiace > 0, "Miesiące muszą być dodatnią liczbą całkowitą"
    assert isinstance(kapitalizacja, int) and kapitalizacja > 0, "Kapitalizacja musi być dodatnią liczbą całkowitą"

    saldo = kwota
    przebieg = []
    miesieczna_stopa = oprocentowanie / 100 / 12
    naliczone_odsetki = 0

    for miesiac in range(1, miesiace + 1):
        odsetki = saldo * miesieczna_stopa
        naliczone_odsetki += odsetki

        if miesiac % kapitalizacja == 0 or miesiac == miesiace:
            saldo += naliczone_odsetki
            naliczone_odsetki = 0

        przebieg.append(round(saldo, 2))

    return {
        "koncowa_kwota": round(saldo, 2),
        "przebieg": przebieg
    }


print(lokata(10000, 12, 6, 1))