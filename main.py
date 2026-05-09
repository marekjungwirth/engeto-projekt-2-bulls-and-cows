import random
import time

def scoring(final_number: str, players_number: str) -> tuple[int, int]:
    """
    Compares the player's guess with the generated secret number.
    Returns the number of bulls (correct digit and position) and cows (correct digit, wrong position).
    """
    cows = 0
    bulls = 0
    for index, digit in enumerate(players_number):
        if digit == final_number[index]:
            bulls += 1
        elif digit in final_number:
            cows += 1
    return bulls, cows

def generate_secret_number() -> str:
    """
    Generates a random 4-digit number with unique digits.
    The number does not start with a zero.
    """
    while True:
        random_number = str(random.randint(1000, 9999))
        if len(random_number) == len(set(random_number)):
            return random_number
        
# Variables for easier change of the rules of the game, if needed in the future.
SECRET_LENGTH = 4
SEPARATOR = "-" * 47

if __name__ == "__main__":
    while True:    
        print(
            "Hi there!",
            SEPARATOR,
            f"I've generated a random {SECRET_LENGTH} digit number for you.",
            "Let\'s play a bulls and cows game.",
            SEPARATOR, sep="\n"
            )

        final_number = generate_secret_number()

        iterations = 0

        start_time = time.time()

        while True:
            players_number = input("Enter a number: ")
            print(SEPARATOR)

            if not players_number.isdigit():
                print("The input must be a number!")
                continue

            if len(players_number) != SECRET_LENGTH:
                print(f"The number must be exactly {SECRET_LENGTH} characters long!")
                continue

            if len(set(players_number)) != SECRET_LENGTH:
                print("The number must not have any duplicates!")
                continue

            if players_number[0] == "0":
                print ("The number must not begin with a zero!")
                continue

            iterations += 1

            final_bulls, final_cows = scoring(final_number, players_number)

            if final_bulls == SECRET_LENGTH:
                finish_time = time.time()
                total_seconds = int(finish_time - start_time)

                gameplay_time_list = []

                hours = total_seconds // 3600
                minutes = (total_seconds % 3600) // 60
                seconds = total_seconds % 60

                if hours > 0:
                    gameplay_time_list.append(f"{hours}h")
                if minutes > 0:
                    gameplay_time_list.append(f"{minutes}m")
                gameplay_time_list.append(f"{seconds}s")

                gameplay_time_final = " ".join(gameplay_time_list)

                print("Correct, you've guessed the right number",
                    "\nIn", iterations, "guesses!",
                    "\nWhich in total took you", gameplay_time_final,
                    "\n" + SEPARATOR,
                    "\nThat\'s amazing!"
                )
                break
            else:
                if final_bulls == 1:
                    bull_word = "bull"
                else:
                    bull_word = "bulls"
                if final_cows == 1:
                    cows_word = "cow"
                else:
                    cows_word = "cows"
                
                print(
                    final_bulls, bull_word + ",", final_cows, cows_word,
                    "\n" + SEPARATOR
                )

        while True:            
            repetition = input("Would you like to play again?\nAnswer by writing yes or no, please.")
            print(SEPARATOR)
            if repetition == "no":
                print("Thanks for playing! Bye.")
                exit()
            elif repetition == "yes":
                break
            else:
                print("Please, write exactly either yes or no.")

