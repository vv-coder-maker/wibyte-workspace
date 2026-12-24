import time



def typewriter(text, delay=0.05):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()  # Move to the next line when done


typewriter("So you want to schedule an meeting with me ???")
typewriter("Alright, but...")
typewriter("First you have to pass this quiz")
print(); 



#answer = input("Tell a word\n")
#print(answer, 'apple', sep='')
#print(answer.strip(), 'apple', sep='')


answer = input("ok, who is the goat, me or ronaldo?")


# Notice the use of lower()

if answer.lower() == "you":
    typewriter("duh, who else would it be?")
else:
    typewriter("bruh, your chance of getting to meet me in person are even lower than your grades")
    print() 
    print()
    typewriter("l")
    typewriter("l")
    typewriter("l")
    typewriter("llllll")
    print()
    print()
    print()




answer = input("Give me an 15 letter English word with every single vowel in it, including Y.")
if len(answer) == 15:
    typewriter("Your word has 15 letters ...")
    count_a = answer.count('a')
    count_e = answer.count('e')
    count_i = answer.count('i')
    count_o = answer.count('o')
    count_u = answer.count('u')
    count_y = answer.count('Y')

else:
    typewriter("you failed, failure.")
    
    count_vowels = count_a+count_e+count_i+count_o+count_u+count_y 
    if count_a or count_e or count_i or count_o or count_u or count_vowels> 0:
        typewriter("That was for dummies, you shouldn't feel pround about that.")
        typewriter("You were also very slow.")
    elif count_a or (count_e) or (count_i) or (count_o) or (count_u) or (count_y) <0:
        
        typewriter("Are you deaf, or do you just have 20 iq?")
        

    

print()
sentence = input("ok, tell me a sentence ending in ' chud is the best.' (no question please)\n")

if sentence.endswith('chud is the best'):
    typewriter("Haven't you learnt about punctuations?")
elif sentence.endswith('wise assistant.'):
    len_first = sentence.find('chud is the best. ')
    if len_first < 13:
        typewriter("oh my god the first word is so short it's not even 13 letters long!")
else:
    typewriter("Stop being so annoying.")

print()   
typewriter("Ok, pick your preferred appointment time for next Monday(A/B/C/D)")
typewriter("A. 8 mins past midnight", "B. 16 mins before sunrise", sep='\t'); 
typewriter("C. 24 mins before noon", "D. 48 mins after sunset", sep='\t');
appointment = input('Select your slot (A/B/C/D)\n')

if appointment == 'A':
    typewriter("Oh my god, how jobless are you? You want to meet me at Midnight?!! ARE YOU MAD?!?.")
elif appointment == 'B':
    typewriter("Are you crazy? how do you not exercise? Gee, you moust be real chunky.")
elif appointment == 'C':
    typewriter("Now you're telling me that you don't eat luch.")
else:
    typewriter("I guess this is fine")

print()
typewriter("I so relieved that this is over.....")




          