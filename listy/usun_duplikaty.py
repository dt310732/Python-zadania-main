
def usun_duplikaty(napis: str) -> str:
    assert isinstance(napis, str) ,"Napis musi byc typu string"
    wynik = ""
    for znak in napis:
        if znak not in wynik:
            wynik += znak
    return wynik

txt = usun_duplikaty("ala//!!2554")
print(txt)