import random

def generate_ticket():
    ticket = random.sample(range(1, 21), 5)
    ticket.sort()
    return ticket

def tambola_game():
    numbers = list(range(1, 21))
    random.shuffle(numbers)

    print("=== Tambola Game (3 Players | Numbers 1–20) ===\n")

    players = {
        "Player 1": generate_ticket(),
        "Player 2": generate_ticket(),
        "Player 3": generate_ticket()
    }

    matched = {
        "Player 1": [],
        "Player 2": [],
        "Player 3": []
    }

    print("Tickets:")
    for player, ticket in players.items():
        print(player, ":", ticket)
    print()

    for num in numbers:
        input("Press Enter to call next number...")
        print("\nNumber called:", num)

        for player in players:
            if num in players[player]:
                matched[player].append(num)
                print(player, "matched", num)

                if sorted(matched[player]) == players[player]:
                    print("\n🎉", player, "wins the game! 🎉")
                    return

        print("\nMatched status:")
        for player in matched:
            print(player, ":", matched[player])
        print()

    print("Game Over! No winner.")

tambola_game()
