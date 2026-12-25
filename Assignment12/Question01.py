#Write program which accepts one character and checks whether it is vowel or consonant.
#Input : a
#Output : vowel

def CheckVowel(c):
    char = c.lower() 
    if char == "a":
        print(c, " is vowel.")
    elif char == "e":
        print(c, " is vowel.")
    elif char == "i":
        print(c, " is vowel.")
    elif char == "o":
        print(c, " is vowel.")
    elif char == "u":
        print(c, " is vowel.")
    else:
        print(c, " is consonant.")
    

def main():
    Letter = input("Enter Letter : ")
    CheckVowel(Letter)

if __name__ == "__main__":
    main()