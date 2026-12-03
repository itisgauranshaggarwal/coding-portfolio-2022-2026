import random

def intro():
    print('###################')
    print('##### CRICKET #####')
    print('###################\n\n')


def coin_toss():
    choices = ['heads', 'tails']

    while True:
        player_choice = input("Toss - choose Heads or Tails: ").lower().strip()
        if player_choice in choices:
            break
        print("Invalid choice! Please choose 'heads' or 'tails'.")

    bot_choice = random.choice(choices)
    print(f"Bot chooses: {bot_choice}")

    toss_result = random.choice(choices)
    print(f"Toss result: {toss_result}")

    if player_choice == toss_result:
        print("You won the toss!")
        return "player"
    else:
        print("Bot won the toss!")
        return "bot"


def choose_batting(winner):
    if winner == "player":
        while True:
            choice = input("Choose Batting or Bowling: ").lower().strip()
            if choice in ["batting", "bowling"]:
                return choice
            print("Invalid choice! Type 'batting' or 'bowling'.")
    else:
        choice = random.choice(["batting", "bowling"])
        print(f"Bot chooses: {choice.capitalize()}")
        return choice


def play_innings(batsman):
    score = 0
    print(f"\n--- {batsman.upper()} IS BATTING ---\n")

    while True:
        # player batting
        if batsman == "player":

            # player enters first
            while True:
                try:
                    player_num = int(input("Choose a number (1–20): "))
                    if 1 <= player_num <= 20:
                        break
                except:
                    pass
                print("Invalid! Enter a number between 1 and 20.")

            # bot reveals AFTER player enters
            bot_num = random.randint(1, 20)
            print(f"Bot bowls: {bot_num}")

            if player_num == bot_num:
                print("You are OUT!")
                break

            score += player_num
            print(f"Your score: {score}\n")

        # bot batting
        else:

            # player bowls FIRST
            while True:
                try:
                    player_num = int(input("Ball (1–20): "))
                    if 1 <= player_num <= 20:
                        break
                except:
                    pass
                print("Invalid! Enter a number between 1 and 20.")

            # bot reveals AFTER player bowls
            bot_num = random.randint(1, 20)
            print(f"Bot chooses: {bot_num}")

            if bot_num == player_num:
                print("Bot is OUT!")
                break

            score += bot_num
            print(f"Bot score: {score}\n")

    return score


def match():
    intro()

    # TOSS
    toss_winner = coin_toss()

    # CHOICE
    first_choice = choose_batting(toss_winner)

    if first_choice == "batting":
        first_batsman = toss_winner
    else:
        first_batsman = "bot" if toss_winner == "player" else "player"

    second_batsman = "player" if first_batsman == "bot" else "bot"

    # INNINGS 1
    score1 = play_innings(first_batsman)
    print(f"\n{first_batsman.capitalize()} scored: {score1}")

    print("\n--- SECOND INNINGS ---")
    print(f"{second_batsman.capitalize()} needs {score1+1} to win!\n")

    # INNINGS 2
    score2 = play_innings(second_batsman)
    print(f"\n{second_batsman.capitalize()} scored: {score2}")

    # RESULT
    print("\n=== MATCH RESULT ===")
    if score2 > score1:
        print(f"{second_batsman.capitalize()} wins!")
    elif score1 > score2:
        print(f"{first_batsman.capitalize()} wins!")
    else:
        print("Match TIED!")


def main():
    while True:
        match()
        again = input("\nPlay again? (yes/no): ").lower().strip()
        if again != "yes":
            print("Thanks for playing!")
            break


main()
