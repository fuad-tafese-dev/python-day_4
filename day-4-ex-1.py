import random

print("Welcome to Head or Tail Game!")
print("plies enter the correct spelling 'Head' or 'Tail' otherwise you go to lose")
a = input("Type Head Or Tail \n")
random_string = random.randint(0, 10)
#b = 2 * random_string
#if random_string == 2 * random_string:
  #  print("even")
#else:
  #  print("odd")

if (random_string == 0 or random_string == 2 or random_string == 4 or random_string == 6 or random_string == 8 or random_string == 10) and (a == "Head" or a == "Tail"):
    print("Head")
elif (random_string == 1 or random_string == 3 or random_string == 5 or random_string == 7 or random_string == 9) and (a == "Head" or a == "Tail"):
    print("Tail")
else:
    print(" You type a wrong spelling ")
if (random_string == 2 or random_string == 4 or random_string == 6 or random_string == 8 or random_string == 10) and (a == "Head"):
    print("You win! ")
elif (random_string == 1 or random_string == 3 or random_string == 5 or random_string == 7 or random_string == 9) and (a == "Tail"):
    print(" You win ")
else:
    print(" You lose ")
# print(random_string)

#a = "jdccjio"
#print(len(a))

