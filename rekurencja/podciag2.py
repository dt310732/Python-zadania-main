
def longest_substring(s):
    if not isinstance(s,str):
        raise TypeError("Napis musi być stringiem")
    
    wynik = []
    max_length = 0
    

    for index in range(len(s)):
        seen = set()
        current = ""
        for znak in s[index:]:
            if znak in seen:
                break
            seen.add(znak)
            current += znak
        if max_length < len(current):
            max_length = len(current)
            wynik = [current]
        elif max_length == len(current) and current not in wynik:
            wynik.append(current)

    return wynik

tests = [
    "abcabcbb",
    "bbbbb",
    "pwwkew",
    "",
    "a",
    "ab",
    "abba",
    "dvdf",
    "anviaj",
    "abcdef",
    "abcdeafgh",
    "tmmzuxt",
    "ohvhjdml",
    "123abg4431abg54"
]

for x in tests:
    print(f'{x} -> {longest_substring(x)}')