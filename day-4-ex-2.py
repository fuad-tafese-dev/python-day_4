#Password Generator Project
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters= int(input("How many letters would you like in your password?\n")) 
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))
random_nr_letters = []
random_nr_symbols = []
random_nr_numbers = []
for num in range(0, nr_letters):
    random_nr_letters += letters[random.randint(0, len(letters) - 1)]
for num in range(0, nr_symbols):
    random_nr_symbols += symbols[random.randint(0, len(symbols) - 1)]
for num in range(0, nr_numbers):
    random_nr_numbers += numbers[random.randint(0, len(numbers) - 1)]
print(random_nr_letters)
print(random_nr_numbers)
print(random_nr_symbols)

password_without_random = random_nr_letters + random_nr_numbers + random_nr_symbols
print(password_without_random)
random_number_list = []
random_number = 0
password_with_random = []
while len(password_with_random) != len(password_without_random):
    n = random.randint(0, len(password_without_random) - 1)
    random_number_list += str(n)
    if n not in password_with_random:
        password_with_random += password_without_random[n]

print(password_with_random)