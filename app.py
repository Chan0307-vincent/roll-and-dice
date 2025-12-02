numbers = [9, 5, 3, 4, 5, 6, 7, 8, 8, 9]
unique = []
for number in numbers:
    if number not in unique:
        unique.append(number)

print(unique)
