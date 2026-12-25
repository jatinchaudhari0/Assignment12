#Write a program which accepts one number and prints that many numbers in reverse ordwer.

def PrintNo(No):
    for i in range(No,0,-1):
            print(i)

def main():
    Num = int(input("Enter Number : "))
    PrintNo(Num)

if __name__ == "__main__":
    main()