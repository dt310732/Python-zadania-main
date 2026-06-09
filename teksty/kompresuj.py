def podziel_na_bloki(napis: str) -> list[str]:
    bloki = []
    blok = ""

    for znak in napis:
        if blok == "":
            blok = znak
        elif znak == blok[-1]:
            blok += znak
        else:
            bloki.append(blok)
            blok = znak

    if blok != "":
        bloki.append(blok)

    return bloki


def kompresuj(napis: str) -> str:
    assert isinstance(napis, str),"Napis musi byc typu string"
    wynik = ""

    for blok in podziel_na_bloki(napis):
        wynik += blok[0] + str(len(blok))

    return wynik

print(kompresuj(""))          
