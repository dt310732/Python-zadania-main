import random

numbers = [random.randint(-100,100) for _ in range(10)]


def quick_sort(numbers):
    if len(numbers) <= 1:
        return numbers
    
    pivot = random.choice(numbers)

    mniejsze = [x for x in numbers if x < pivot]
    rowne = [x for x in numbers if x == pivot]
    wieksze = [x for x in numbers if x > pivot]

    return quick_sort(mniejsze) + rowne + quick_sort(wieksze)

print(quick_sort(numbers))