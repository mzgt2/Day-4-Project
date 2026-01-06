# Day-4-Project

# Rock Paper Scissors game

A command-line Rock Paper Scissors game where you play against the computer.

## About

Simple Python game built to practice working with user input, random selection, and conditional logic. You choose rock, paper, or scissors, the computer makes a random choice, and the winner is determined by the classic rules.

## How to Play

Run the game:
```bash
python rock_paper_scissors.py
```

Enter your choice when prompted:
- **0** = Rock
- **1** = Paper
- **2** = Scissors

The computer makes its choice randomly, and the winner is displayed.

## Example Game
```
What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors.
> 1
You chose:
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)

Computer chose:
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

You win!
```

## Game Rules

Standard Rock Paper Scissors:
- Rock beats Scissors
- Scissors beats Paper
- Paper beats Rock
- Same choice = Tie

## What I Learned

- Using the `random` module to generate computer choices
- Storing multi-line strings (ASCII art) in variables
- Comparing values with nested if/elif/else statements
- Handling invalid input with else conditions
- Using f-strings to format output

## Code Structure

1. Define ASCII art for rock, paper, scissors
2. Get player input (0, 1, or 2)
3. Computer randomly selects from the same options
4. Compare choices using if/elif/else logic
5. Display result (win/lose/tie)

## Potential Improvements

Ideas if I expand this later:
- Add input validation loop (keep asking until valid input)
- Track score across multiple rounds
- Add best-of-5 or best-of-10 mode
- Add Rock-Paper-Scissors-Lizard-Spock variant
- Refactor nested if/elif with a lookup dictionary

---

*Learning project - practicing Python random module and conditionals*
