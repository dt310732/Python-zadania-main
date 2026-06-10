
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

print(helper("aabcd"))