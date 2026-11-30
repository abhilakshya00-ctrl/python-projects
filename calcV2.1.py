a = int(input("enter number: "))
b = int(input("enter number: "))
c = input("Choose your opration '+,-,*,/,%'")
if c == "+":
    print("The sum is:",a+b)
elif c == "-":
    print("The subraction is:",a-b)
elif c == "*":
    print("The product is:",a*b)
elif c == "/":
    if b == 0:
        print("nga, you dumb or what?!")
    else :
        print("The answer is:",a/b)
elif c == "%":
    if b == 0:
        print("nga, you dumb or what?!")
    else :
        print("your answer:",a%b)
else :
    print("nga idk lemme sleep")        