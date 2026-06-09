def znajdz_najdluzsze(tekst: str) -> tuple[str, str]:
    # Remis: wybieram pierwszy znaleziony element.
    najdluzsze_slowo = ""
    najdluzsze_zdanie = ""

    aktualne_slowo = ""
    aktualne_zdanie = ""

    for znak in tekst:
        aktualne_zdanie += znak

        if znak.isalpha():
            aktualne_slowo += znak
        else:
            if len(aktualne_slowo) > len(najdluzsze_slowo):
                najdluzsze_slowo = aktualne_slowo
            aktualne_slowo = ""

        if znak in ".!?":
            kandydat = aktualne_zdanie.strip()
            if len(kandydat) > len(najdluzsze_zdanie):
                najdluzsze_zdanie = kandydat
            aktualne_zdanie = ""

    if len(aktualne_slowo) > len(najdluzsze_slowo):
        najdluzsze_slowo = aktualne_slowo

    kandydat = aktualne_zdanie.strip()
    if len(kandydat) > len(najdluzsze_zdanie):
        najdluzsze_zdanie = kandydat

    return najdluzsze_slowo, najdluzsze_zdanie


def najdluzsze_slowo(tekst: str) -> str:
    return znajdz_najdluzsze(tekst)[0]


def najdluzsze_zdanie(tekst: str) -> str:
    return znajdz_najdluzsze(tekst)[1]


tekst = "Zażółć gęślą jaźń. Żółw spaceruje powoli!"

slowo, zdanie = znajdz_najdluzsze(tekst)
print(slowo)   # Programowanie
print(zdanie)  # Programowanie jest ciekawe, prawda?