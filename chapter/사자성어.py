
import time
import os
import csv
import random


name = input('What is your name?')  

print('Hi, ' + name, 'Time to play 사자성어 game!')
print()

time.sleep(1)

print('Start Loading...')
print()

time.sleep(0.5)

words = []

with open('4word_list.txt', 'r', encoding='UTF-8') as f:

    reader = csv.reader(f)

    next(reader) 

    for c in reader:

        words.append(c)


random.shuffle(words)
q = random.choice(words)


word = q[0].strip() 
guesses = ''  
turns = 10 


while turns > 0:

    failed = 0  

    for char in word:

        if char in guesses:
            print(char, end=' ') 

        else:
            print('_', end=' ') 
            failed += 1

    if failed == 0: 

        print()
        print()
        print('Congratulations! The Guesses is correct')

        restart = input('more game? (y or n): ')

        if restart == 'y':
            failed = 10
            turns = 10
            guesses = ''
            continue

        elif restart == 'n':
            break
            
    print()
    print()
    print('Hint : {}'.format(q[1].strip()))

    guess = input('guess a character : ')

    guesses += guess 

    if guess not in word:

        turns -= 1
        print('Ooops') 
        print("You have", turns, "more guesses!")

        if turns == 0:

            print('You hanman game fails. Bye!')
            restart = input('more game? (y or n): ')

            if restart == 'y':
                failed = 10
                guesses = ''
                turns = 10
                continue

            elif restart == 'n':
                break
    
