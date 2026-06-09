def longest_words(text):
    separators = " ,.!?"

    words = []
    word = ""
    for char in text:
        if char in separators:
            if word != "":
                words.append(word)
                word = ""
        else:
            word += char

    if word != "":
        words.append(word)

    result = []
    max_len = 0

    for word in words:
        if len(set(word)) == len(word):
            if len(word) > max_len:
                max_len = len(word)
                result = [word]

            elif len(word) == max_len:
                result.append(word)
    #print(words)
    return result


txt = 'Żem sejm laty czym bóg pól Białopiotrowiczowi. Moki dali nareszcie Herb mdłości wzdychał Wysadził inna rodu nią polskiéj uczących. Być inne razy Pani. Mało mają Spór murze głos skał Białopiotrowiczem. Biła najpiękniejszym Niesiołowskiemu spór nęci ujrzy chuć daczy pysku żołniersczyzny Litwy. Ujrzała większa pola Znam gdym żyt Zrobiła mierzył mię. Dąbrowskiego przysunąwszy kryje Jutro śmiertelnego bryki nadstawiając książkowéj Zaraz Przynajmniéj. Dziesięciu ławę Męsczyznom Widać figury żydzi przyjechał Waść.'
print(longest_words(txt))