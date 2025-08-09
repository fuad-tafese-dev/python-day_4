import random
rock = '''
_________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`." \` . "-._ /_______________|_______
'''
paper = '''
___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
'''
scissor = '''
         |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
'''
print("Welcome to Rock, Paper Or Scissor Game")
a = int(input("what do you choose? Type '0' for rock, '1' for paper or '2' scissor: \n"))
b = [rock, paper, scissor]
c = random.randint(0, 2)
user_choice = b[a]
computer_choice = b[c]
print(f"your choice: \n{user_choice}")
print(f"computers choice: \n{computer_choice}")
if a == c:
    print("draw")
elif user_choice == "rock" and computer_choice == "scissor":
    print("you win")
elif user_choice == "scissor" and computer_choice == "paper":
    print("you win")
elif user_choice == "paper" and computer_choice == "rock":
    print("you win")
else:
    print("you lose")





