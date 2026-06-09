def longest_substrings(s):
    assert isinstance(s, str) ,"Napis musi byc typu string"
    wynik = []
    max_len = 0

    for start in range(len(s)):
        seen = set()
        fragment = ""
        for znak in s[start:]:
            if znak in seen:
                break
            seen.add(znak)
            fragment += znak
        if len(fragment) > max_len:
            max_len = len(fragment)
            wynik = [fragment]
        elif len(fragment) == max_len and fragment not in wynik:
            wynik.append(fragment)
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
    print(f'{x} -> {longest_substrings(x)}')
