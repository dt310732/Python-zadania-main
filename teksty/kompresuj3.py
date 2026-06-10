
def podziel_na_bloki(napis: str) -> list:
    if not isinstance(napis, str):
        raise TypeError("Napis musi być typu string")
    if not napis:
        return []
    
    bloki = []
    blok = napis[0]

    for index in range(1,len(napis)):
        if napis[index] == napis[index - 1]:
            blok += napis[index]
        else:
            bloki.append(blok)
            blok = napis[index]
    
    #ostatni znak 
    bloki.append(blok)
    
    return bloki

def kompresuj(bloki: list) -> str:
    wynik = ""

    for blok in podziel_na_bloki(bloki):
        wynik += blok[0] + str(len(blok))
    
    return wynik

    
print(kompresuj("aabcdd"))