
def helper(napis: str):
    if napis == "":
        return []

    bloki = []
    blok = napis[0]
    for index in range(1, len(napis)):
        if napis[index] == napis[index - 1]:
            blok += napis[index]
        else:
            bloki.append(blok)
            blok = napis[index]

    bloki.append(blok)

    return bloki

def zlicz(bloki):
    wynik = ""

    for slowo in bloki:
        wynik += slowo[0] + str(len(slowo))
    
    return wynik
print(helper("abcd"))
#print(zlicz(helper("aabcdd")))