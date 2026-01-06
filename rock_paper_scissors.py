import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
selection = input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors.\n")
player_bank = [rock, paper, scissors]
computer_bank = [rock, paper, scissors]
computer_selection = random.choice(computer_bank)

if selection == "0":
    print(f"You chose:\n{rock}\nComputer chose:\n{computer_selection}")
    if computer_selection == rock:
        print("Tie.")
    elif computer_selection == paper:
        print("You lose.")
    elif computer_selection == scissors:
        print("You win!")
elif selection == "1":
    print(f"You chose:\n{paper}\nComputer chose:\n{computer_selection}")
    if computer_selection == rock:
        print("You win!")
    elif computer_selection == paper:
        print("Tie.")
    elif computer_selection == scissors:
        print("You lose.")
elif selection == "2":
    print(f"You chose:\n{scissors}\nComputer chose:\n{computer_selection}")
    if computer_selection == rock:
        print("You lose.")
    elif computer_selection == paper:
        print("You win!")
    elif computer_selection == scissors:
        print("Tie.")
else:
    print("Invalid selection, please enter 0, 1 , or 2.")
