# print("THE PERFCECT GUESS GAME\nENJOY...\nYou have to guess a number from 1-100")
# import random
# numberr = random.randint(1,100)
# class Perfect_Guess:
#         def __init__(self):
            
#             if guess > numberr:
#                 print("Lower please...")
#             elif guess < numberr:
#                 print("Higher please...")
#             elif guess == numberr:
#                 print("YATAAAAA WINNNNNNNN")
#             else:
#                 print("Error 404")
        
# a = 0
# b = 0
# while True:
#     guess = int(input("Enter you guess: "))
#     game = Perfect_Guess()
#     a+=1
#     if guess == numberr:
#         print(a)
#         break
# print(b)
# here = f"Total games played:{b}\nTotal guesses in a game:{a}\n"
# with open("score.txt", "r") as f:
#     here = f.read()
#     lines = here.splitlines(0)
#     b = int(lines[0].split(":")[1])
#     b+=1
# here = f"Total games played:{b}\nTotal guesses in a game:{a}\n"
# with open("score.txt", "w") as f:
#     f.write(here)

     
import random
n = random.randint(1,100)
a =-1
guesses = 1
while a != n:
    a = int(input("Guess the number plaese: "))
    if a > n:
        print("Lower number please...")
        guesses += 1
    else:
        print("Higher number please...")
        guesses += 1
print(f"You have guessed the number corretly in {guesses} attempts")