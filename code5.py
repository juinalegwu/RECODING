def count_letter(text, letter):
    count = 0
    text = text.lower()
    letter = letter.lower()
    
    for char in text:
        if char == letter:
            count = count + 1
    return count
print(count_letter("Banana", "a"))
print(count_letter("Mississippi", "S"))
print(count_letter("Python", "z"))
print(count_letter("", "a"))
