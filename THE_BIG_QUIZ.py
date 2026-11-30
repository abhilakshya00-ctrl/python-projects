# Quiz
quiz = {"What is the capital of India?": "New Delhi",
    "Who invented Python?": "Guido van Rossum",
    "What does CPU stand for?": "Central Processing Unit",
    "How many bits are in a byte?": "8",
    "What does HTML stand for?": "HyperText Markup Language",
    "Which planet is known as the Red Planet?": "Mars",
    "What is the chemical formula of water?": "H2O",
    "Who wrote Romeo and Juliet?": "William Shakespeare",
    "What is the largest ocean in the world?": "Pacific Ocean",
    "How many sides does a hexagon have?": "6"
}

question = list(quiz.keys())[0]
a = 0
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

question = list(quiz.keys())[1]
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

question = list(quiz.keys())[2]
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

question = list(quiz.keys())[3]
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

question = list(quiz.keys())[4]
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

question = list(quiz.keys())[5]
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

question = list(quiz.keys())[6]
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

question = list(quiz.keys())[7]
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

question = list(quiz.keys())[8]
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

question = list(quiz.keys())[9]
answer = input(question + " ").lower().strip()
if answer == quiz[question].lower():
    print("Correct you got a point baby.")
    a += 1
else:
    print("Oh hell nahh")

print("Final Score;",a)

if a == 10:
    print("NO WAYYY A PERFECT SCORE!!!")
else:
    print("not a perfect score, mate")
