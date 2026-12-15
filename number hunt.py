RED = '\033[31m'
GREEN ='\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
RESET = '\033[0m'






import time
def typewriter(text, delay=0.05):
  for char in text:
    print(char, end="", flush=True)
    time.sleep(delay)
  print()  # Move to the next line when done

import random 
n = random.randint(1, 100)

typewriter(f'{GREEN}I have selected a number between 1 and 100. Can you guess?')


attempts = 0



done = False

while not done:
  guess = int(input('Guess the number\n'))
    
  attempts = attempts + 1
  
  if guess > n:
    typewriter('My number is smaller than that.\n')
      
  if guess < n:
    typewriter('My number is larger than that.\n')
    
  if guess == n:
   typewriter('Good Job,you guessed correctly.')
   typewriter('You took ', attempts, 'attempts to guess it.')
   done = True

print()
print()
done = False

print('Now your chance. You select a number between 1 and 100')
print('Click enter when ready')

input()



guess = 0
attempts = 0
guess_step = 10; 
prev_answer = 'l'

while not done:
    
    answer = input('Is it '+ str(guess) + '? (y = Yes, s = smaller than that, l = larger than that) \n')
    attempts = attempts + 1 

    if attempts > 1: 
      if answer != prev_answer:
        
        guess_step = guess_step - 1
      
    prev_answer = answer
  
    if answer.lower() == 's':
        guess = guess - guess_step
    
    if answer.lower() == 'l':
        guess = guess + guess_step
    
    if answer.lower() == 'y':
      print('Bingo, I got it.')
      print('I took ', attempts, 'attempts to guess it.')
      done = True
    
print()
print()

print('I think I can do it smarter ... ')
print('Let me try binary search ... ')

# binary search

done = False
low = 0
high = 100
guess_step = 0
attempts = 0

while not done:
    guess = round((low + high)/2)
    answer = input('Is it '+ str(guess) + '? (y = Yes, s = smaller than that, l = larger than that) \n')
    attempts = attempts + 1 

    if answer.lower() == 's':
        high = guess
    
    if answer.lower() == 'l':
        low = guess
    
    if answer.lower() == 'y':
      print('Bingo, I got it.')
      print('I took ', attempts, 'attempts to guess it.')
      done = True
    
print()
print()