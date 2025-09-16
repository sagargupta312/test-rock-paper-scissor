import random

rock = ("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")

# Paper
paper = ("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")

# Scissors
scissor = ("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")


user_choice = input("R FOR ROCK, S FOR SCISSOR, P FOR PAPER\n").lower()
if user_choice == 'r':
    print(f"YOUR CHOICE:- {rock}")
elif user_choice == 's':
    print(f"YOUR CHOICE:- {paper}")
elif user_choice == 'p':
    print(f"YOUR CHOICE:- {scissor}")

choices = ['ROCK', 'PAPER', 'SCISSOR']
computer_choice = random.choice(choices)
if computer_choice == 'ROCK':
    print(f"COMPUTER CHOICE:- {rock}")
elif computer_choice == 'SCISSOR':
    print(f"COMPUTER CHOICE:- {scissor}")
elif computer_choice == 'PAPER':
    print(f"COMPUTER CHOICE:- {paper}")


if computer_choice == user_choice:
    print("draw")
elif user_choice == 'p' and computer_choice == 'ROCK':
    print("you win")
elif user_choice == 'p' and computer_choice == "PAPER":
    print("draw")
elif user_choice == 'p' and computer_choice == 'SCISSOR':
    print("you loose")
elif user_choice == "r" and computer_choice == "SCISSOR":
    print("you win")
elif user_choice == "r" and computer_choice == "PAPER":
    print("you loose")
elif user_choice == "r" and computer_choice == "ROCK":
    print("draw")
elif user_choice == "s" and computer_choice == "SCISSOR":
    print("draw")
elif user_choice == "s" and computer_choice == "PAPER":
    print("win")
elif user_choice == "s" and computer_choice == "ROCK":
    print("loose")

