guessed_number = 0
secret_number = 9

while guessed_number != secret_number:
    guessed_number = int(input("Guess the secret number: "))
    if guessed_number == secret_number:
        print("Congratulations! guessed number is correct, cheers")
    else:
        print("guessed number is wrong")




