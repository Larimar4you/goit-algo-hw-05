"""Реалізуйте двійковий пошук для відсортованого масиву з дробовими числами. Написана функція для двійкового пошуку повинна повертати кортеж, де першим елементом є кількість ітерацій, потрібних для знаходження елемента. Другим елементом має бути "верхня межа" — це найменший елемент, який є більшим або рівним заданому значенню."""


def binary_search(arr, x):
    low = 0
    high = len(arr) - 1
    mid = 0
    iterations = 0
    upper_line = None

    while low <= high:
        iterations = +1
        mid = (high + low) // 2

        #  якщо значення посередині >= x — потенційна верхня межа
        if arr[mid] >= x:
            upper_line = arr[mid]
            high = mid - 1  # шукаємо ще меншу підходящу

        else:
            low = mid + 1 

    return iterations, upper_line


arr = [2, 3, 4, 10, 40]
x = 10
iters, ul = binary_search(arr, x)

print("Iterations:", iters)

print("Upper line:", ul)
