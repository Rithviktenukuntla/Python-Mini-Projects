import  random

number_to_guess = random.randint(1, 100)
while True:
    try:
        user_input = int(input("Guess the number between 1 to 100 :"))
        if user_input > number_to_guess:
            print(" To high! ")
        elif user_input < number_to_guess:
            print(" TO low!")
        else:
            print("Congrats! Your guess is correct")
            break
    except ValueError:
        print("Enter valid number5")