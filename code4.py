def count_divisible(numbers, divisor):
    count = 0
    for number in numbers:
        if number % divisor == 0:
            count = count + 1
    return count
print(count_divisible([3, 6, 7, 9, 12],3))
print(count_divisible([10, 20, 35, 40],10))
print(count_divisible([0, 5, 10],5))
print(count_divisible([1, 2, 4],5))
