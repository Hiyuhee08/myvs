'''chapter10_02_hangman.py v1.0'''

import time
import os
import csv
import random
#import winsound

name = input('What is your name?')  # 유저이름 입력
print('Hi, ' + name, 'Time to play hangman game!')
print()
time.sleep(1)

print('Start Loading...')
print()
time.sleep(0.5)

# CSV 단어 리스트
words = []

# 문제 CSV 파일 로드
with open('word_list.txt', 'r', encoding='UTF-8') as f:
    reader = csv.reader(f) #reader에 f
    # Header skip
    next(reader) #다음으로 넘김 첫번째칸을 넘김
    for c in reader:
        words.append(c)

# 리스트 섞기
random.shuffle(words) #섞고
q = random.choice(words) #뽑아뽀아 뽀아 뽀아
#print(q)

word = q[0].strip()  # 정답단어 words에잇어

guesses = ''  # 추측 단어

turns = 10  # 기회

# 핵심 loop. 찬스가 남아 있는 경우
while turns > 0:

    failed = 0  # 실패 횟수
    for char in word:
        if char in guesses:
            print(char, end=' ')  # 추측단어출력
        else:
            print('_', end=' ')  # 틀린 경우
            failed += 1
    if failed == 0:  # 추측이 성공한 경우
        print()
        print()
        #winsound.PlaySound('./sound/good.wav', winsound.SND_FILENAME)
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

    #추측 단어 문자 단위 입력
    print()
    # 힌트
    print('Hint : {}'.format(q[1].strip()))
    guess = input('guess a character : ')

    guesses += guess  # 단어 더하기

    if guess not in word:
        turns -= 1
        #winsound.PlaySound('./sound/bad.wav', winsound.SND_FILENAME)
        print('Ooops')  # 오류 메시지
        print("You have", turns, "more guesses!")

        if turns == 0:
           # winsound.PlaySound('./sound/bad.wav', winsound.SND_FILENAME)
            print('You hanman game fails. Bye!')
            restart = input('more game? (y or n): ')
            if restart == 'y':
                failed = 10
                guesses = ''  # 추측 단어
                turns = 10
                continue
            elif restart == 'n':
                break
    

