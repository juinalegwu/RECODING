#write a function that returns the index of the smallest number in a list if the smallest value appears more than once return the index value
def index_of_smallest(numbers):
    if not numbers:
        return -1
    smallest_index = 0
    for i in range(1, len(numbers)):
        if numbers[i] < numbers[smallest_index]:
            smallest_index = i 
    return smallest_index
print(index_of_smallest([8, 3, 12, 1, 7]))
print(index_of_smallest([-3, -10, -1, -6]))
print(index_of_smallest([4, 2, 9, 2]))
print(index_of_smallest([]))
