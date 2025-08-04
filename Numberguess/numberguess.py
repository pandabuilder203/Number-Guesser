
"""
Number Guessing Game
Elijah C
10/24
"""
import time, sys, os, random
from start_graphics import *

# print speed controls for ascii graphics
def print_slowly(text):
	for x in text:
		print(x, end=''),
		sys.stdout.flush()
		time.sleep(0.5)
def print_slowly_faster(text):
	for x in text:
		print(x, end=''),
		sys.stdout.flush()
		time.sleep(0.25)
def print_slowly_super_fast(text):
	for x in text:
		print(x, end=''),
		sys.stdout.flush()
		time.sleep(0.002)


# splash screen
def splash_screen():
    os.system('clear')
    graphic = []
    for i in splash_graphics.keys():
        graphic.append(i)
    select = random.choice(graphic)
    print_slowly_super_fast(splash_graphics.get(select))
    time.sleep(6.3)
    os.system('clear')
    setup()


# setup the game
def setup():
    difficulty = input("Select Difficulty: (Easy, medium, Hard, Help)\nChoose:").lower().strip()
    guess_counter = None
    # easy
    if difficulty in ['easy', 'e']:
        guess_counter = 10
        num_pick = random.randint(0, 100)
    # medium
    elif difficulty in ['medium','med','m']:
        guess_counter = 7
        num_pick = random.randint(0, 100)
    # hard
    elif difficulty in ['hard', 'h']:
        guess_counter = 5
        num_pick = random.randint(0, 100)
    # extreme
    elif difficulty in ['extreme', 'ex', 'sp', 'special', 'cheat', '237']:
        guess_counter = 3
        num_pick = random.randint(0, 1000)
    # simple
    elif difficulty == 'simple':
         simple_guesser()
    # help 
    elif difficulty in ['help']:
        about_info = """
Guess the Number 0-100
- easy 10 guesses
- medium 7 guesses
- hard 5 guesses
"""
        print_slowly_super_fast(about_info)
        time.sleep(12)
        os.system('clear')
        setup()
    elif difficulty in ['exit', 'clear', 'quit']:
         exit()
    elif difficulty == "":
        os.system('clear')
        print("Stupid you didn't write anything")
        time.sleep(4)
        os.system('clear')
        setup()
    else:
         print('Invlaid Input')
         setup()
    game_play(guess_counter, num_pick)


# play ball
def game_play(guess_counter, num_pick):
    state = None
    prev_gs = []
    user_guess = None
    while guess_counter > 0:
        os.system('clear')
        print(f"Tries Left:  {guess_counter}")
        print(prev_gs)
        user_guess = int(input("What's your guess?\nGuess:  "))
        prev_gs.append(user_guess)
        if user_guess == num_pick:
            print("You win")
            state = 'win'
            game_over('win')
        elif user_guess > num_pick:
            print("Too High")
            time.sleep(2)
            guess_counter -= 1
            continue
        elif user_guess < num_pick:
            print("Too low")
            guess_counter -= 1
            time.sleep(2)
            continue
        elif user_guess == "":
            os.system('clear')
            print("Genius, you didn't write anything")
            time.sleep(4)
            os.system('clear')
            continue
        elif user_guess is not int: 
            os.system('clear')
            print("Dummy, a letter isn't a number. Try again.")
            time.sleep(4)
            os.system('clear')
            continue
        else:
            print("Invalid Input")
            continue
    else:
        state = 'lose'
        game_over(state)


# game over
def game_over(state):
    if state == "win":
        os.system('clear')
        graphic = []
        for i in win_graphics.keys():
            graphic.append(i)
        select = random.choice(graphic)
        print_slowly_super_fast(win_graphics.get(select))
        time.sleep(7.5)
        os.system('clear')
        play_again = input("Play Again?: \n").lower().strip()
        if play_again in ['y', 'yes', 'play again', 'play']:
             splash_screen()
        elif play_again in ['n', 'no', 'stop', 'end', 'over', 'finish']:
             exit()
    elif state == "lose":
        os.system('clear')
        graphic = []
        for i in lose_graphics.keys():
            graphic.append(i)
        select = random.choice(graphic)
        print_slowly_super_fast(lose_graphics.get(select))
        time.sleep(7.5)
        os.system('clear')
        play_again = input("Play Again?: \n").lower().strip()
        if play_again in ['y', 'yes', 'play again', 'play']:
             splash_screen()
        elif play_again in ['n', 'no', 'stop', 'end', 'over', 'finish']:
             exit()
    else: 
        print_slowly_faster("I dont understand how this happened. This is impossible. I should never print this line of text. You should never see me, if you're reading this somehting awful has happened. Something impossible has happened. This line of code should never be executed.")
        time.sleep(6)
        os.system('clear')
        print("I am going to end the program automatically. If this doesn't work I can't help you. You're on your own. Good luck and Godspeed.")
        time.sleep(5)
        exit()


splash_screen()


"""
Notes: 

Difficulty
- easy (10 guesses, range 100)
- medium (7 guesses, range 1000)
- hard (5 guesses, range 10000)

Game Play 
- Splash Screen
- Play
    - choose diffuculty
        - number picked randomly
    - user guess
        - higher, lower, correct
- Game Over
    - Win screen
    - lose screen
- Play Again? 
"""


# simple version
def simple_guesser():
    num_pick = random.randint(0, 100)
    # print(num_pick)
    guess_counter = 7
    while guess_counter > 0:
        print(f"Tries Left:  {guess_counter}")
        user_guess = int(input("What's your guess?\nGuess:  "))
        if user_guess == num_pick:
            game_over('win')
            break
        elif user_guess > num_pick:
            print("Too High")
            guess_counter -= 1
            continue
        elif user_guess < num_pick:
            print("Too low")
            guess_counter -= 1
            time.sleep(0.002)
            continue
        else:
            print("Invalid Input")
            continue
    else:
        game_over('lose')


