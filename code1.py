#write a function that takes a list of integers and return the largest even number in a list.
def largest_even(numbers):
    largest = None
        

    for num in numbers:
        if num % 2 == 0:
            if largest is None or num > largest:
                largest = num 
    return largest
print(largest_even([3, 8, 15, 22, 7, 14]))
print(largest_even([-8, -2, -14, -6]))
print(largest_even([1, 3, 5]))
print(largest_even([]))
