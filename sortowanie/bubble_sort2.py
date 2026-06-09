import random
numbers = [random.randint(-100, 100) for _ in range(10)]

def bubble_sort(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers) - i -1):
           if numbers[j] > numbers[j+1]:
               numbers[j+1], numbers[j] = numbers[j], numbers[j+1]
    return numbers

print(bubble_sort(numbers)) 
