# import random
# q = 0   
# p = 0
# r = 0
# for hmmm in range(0, 10):
#     a = input("Choose one thing: ").lower().strip()
#     choiceeee = ["snake", "water", "gun"]
#     computer = random.choice(choiceeee)
#     if a == computer:
#         print(f"You chose: {a}\nComputer chose: {computer}")
#         print("It's a draw!")
#         p += 1
#     else :
#         if computer=="snake" and a== "water":
#             print(f"You chose: {a}\nComputer chose: {computer}")
#             print("You Lose!")
#             r += 1
#         elif computer=="water" and a== "gun":
#             print(f"You chose: {a}\nComputer chose: {computer}")
#             print("You Lose!")
#             r += 1
            
#         elif computer=="gun" and a=="snake":
#             print(f"You chose: {a}\nComputer chose: {computer}")
#             print("You Lose!")
#             r += 1
        
#         elif computer=="water" and a== "snake":
#             print(f"You chose: {a}\nComputer chose: {computer}")
#             print("You Win!")  
#             q += 1
#         elif computer=="gun" and a== "water":
#             print(f"You chose: {a}\nComputer chose: {computer}")
#             print("You Win!")
#             q += 1
#         elif computer=="snake" and a=="gun":
#             print(f"You chose: {a}\nComputer chose: {computer}")
#             print("You Win!")
#             q += 1  
#         else:
#             print("uhhhhhhh think yourself man")

# print(f"Wins: {q}\nLoses: {r}\nDraws: {p}")

##########################################################################################
    
import random
q = 0   
p = 0
r = 0
for hmmm in range(0, 10):
    a = input("Choose one thing: ").lower().strip()
    choices = ["snake", "water", "gun"]
    computer = random.choice(choices)
    see = {"snake": "water", "water": "gun", "gun": "snake"}
    if a not in see:
        print("Error 404")
    else:
        if a == computer:
            print(f"You chose: {a}\nComputer chose: {computer}")
            print("It's a draw!")
            p += 1
        elif see[a] == computer:
            print(f"You chose: {a}\nComputer chose: {computer}")
            print("You win!")
            q += 1
        else:
            print(f"You chose: {a}\nComputer chose: {computer}")
            print("You lose!")
            r += 1

print(f"Wins: {q}\nLoses: {r}\nDraws: {p}")

scoress = f"Wins: {q}\nLoses: {r}\nDraws: {p}"
with open("scores.txt", "w") as f:
    f.write(scoress)
    