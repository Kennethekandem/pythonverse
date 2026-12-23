print("---------game time! \n You have 3 guesses and type \033[3mhint\033[0m to get a hint")

secret_word = "giraffe"
guess = ""
guess_count = 0
guess_limit = 3
out_of_guesses = False
hints = ["it is a mammal", "it has a long neck", "it is the tallest animal in the world"]

while guess != secret_word and not(out_of_guesses):
    if guess_limit > 0:
        guess = input("Enter your guess:")

        if(guess == 'hint'):
            print(hints[guess_count])
        elif(guess == secret_word):
            print("you win!")
            break
        else:
            guess_limit -= 1
            print("incorrect! guesses left: " + str(guess_limit))
            guess_count += 1
    else: 
        out_of_guesses = True

if out_of_guesses:
    print("out of guesses -- lost!")