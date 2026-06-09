def czyWystepuje(tekst, wzorzec):
    assert isinstance(tekst, str) and isinstance(wzorzec, str),"tekst i wzorzec muszą byc typu string"
    if wzorzec == "" or len(wzorzec) > len(tekst):
        return -1

    for i in range(0, len(tekst) - len(wzorzec) + 1):
        j = 0

        while j < len(wzorzec) and tekst[i + j] == wzorzec[j]:
            j += 1

        if j == len(wzorzec):
            return [True, [i, i + j - 1]]

    return -1


print(czyWystepuje("INFORMACJA", "MA"))
print(czyWystepuje("INFORMACJA", "ma"))
print(czyWystepuje("aaabb", "a"))
print(czyWystepuje("aaabb", "bb"))
print(czyWystepuje("",""))
print(czyWystepuje(1, "123"))