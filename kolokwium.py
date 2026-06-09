def na_rzymskie(n: int) -> str:
    if not isinstance(n, int):
        raise TypeError("Liczba musi być typu calkowitego")
    if not 1 <= n <= 3999:
        raise ValueError("Liczba musi być z zakresu 1–3999")

    wartosci = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I"),
    ]

    wynik = ""

    for wartosc, symbol in wartosci:
        while n >= wartosc:
            wynik += symbol
            n -= wartosc

    return wynik


def indeks_slow(tekst: str) -> dict:
    if not isinstance(tekst, str):
        raise TypeError("Napis musi być typu string")
    
    tekst = tekst.lower()

    oczyszczony = ""

    for znak in tekst:
        if znak.isalpha():
            oczyszczony += znak
        else:
            oczyszczony += " "

    slowa = oczyszczony.split()

    wynik = {}

    for i in range(len(slowa)):
        slowo = slowa[i]

        if slowo not in wynik:
            wynik[slowo] = []

        wynik[slowo].append(i)

    return wynik


