def sum_above(numbers, limit):
    total = 0
    for number in numbers:
        if number > limit:
            total = total + number
            
    return total
print(sum_above([10, 3, 25, 8, 40],9))
print(sum_above([-5, 4, -1, 6],-2))
print(sum_above([1, 2, 3],10))
print(sum_above([],5))
