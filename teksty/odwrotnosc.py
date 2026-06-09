def czy_odwrotnosc(a: str, b: str) -> bool:
    assert isinstance(a, str) and isinstance(b, str),"Napis musi byc typu string"

    if len(a) != len(b):
        return False

    for i in range(len(a)):
        if a[i] != b[len(b) - 1 - i]:
            return False

    return True

print(czy_odwrotnosc("kot", "tok")) 
print(czy_odwrotnosc("kot", "abc")) 
