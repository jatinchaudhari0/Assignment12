#Write a program which accepts two numbera and prints addition, substraction, multiplication and division.

def Add(No1, No2):
    return No1 + No2

def Sub(No1, No2):
    return No1 - No2

def Multi(No1, No2):
    return No1 * No2

def Div(No1, No2):
    return No1 / No2
    

def main():
    Num1 = int(input("Enter First Number : "))
    Num2 = int(input("Enter Second Number : "))
    Addition = Add(Num1, Num2)
    print("Addition of ", Num1, " and ", Num2, " is : ", Addition)

    Subtraction = Sub(Num1, Num2)
    print("Subtraction of ", Num1, " and ", Num2, " is : ", Subtraction)

    Multiplication = Multi(Num1, Num2)
    print("Multiplication of ", Num1, " and ", Num2, " is : ", Multiplication)

    Division = Div(Num1, Num2)
    print("Division of ", Num1, " and ", Num2, " is : ", Division)

if __name__ == "__main__":
    main()