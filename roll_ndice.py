import random

while True:
    choice = input("roll a dice (y/n): ").lower()
    try:
        if choice == "y" :
            n = int(input("no.of dice: "))
            for i in range(n):
                result = random.randint(1, 6)
                print( f"dice {i+1}: {result} ")
        elif choice == "n":
            print("Thank you for playing!")
            break
        else:
            print("Invalid choice!")
    except ValueError:
        print("Enter valid number")
