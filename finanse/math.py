txns = [1.09, 23.56, 57.84, 4.56, 6.78]
TAX_RATE = .08

def get_price_with_tax(txn):
    return txn * (1 + TAX_RATE)

final_prices = map(get_price_with_tax, txns)
print(final_prices)

sentence = 'always look on the right side of life'
vowels = [i for i in sentence if i in 'aeiou']
print(vowels)


def is_consonant(letter):
    vowels = 'aeiou'
    return letter.isalpha() and letter.lower() in vowels

consonants = [i for i in sentence if is_consonant(i)]
print(consonants)


quote = 'always look on the right side of life'
unique_vowels = (i for i in quote if i in 'aeiou')
print(set(unique_vowels))



list2 = map(lambda x: x**2 ,range(10))
print(list(list2))
