import random
from art import logo
def compare_score(player,computer):
    if player == 21:
        if computer == 21:
            print("Tied!")
        elif computer < 21 or computer > 21:
            print("You got a Black Jack! You win!!")
    elif player < 21:
        if player > computer:
            print("You win!")
        elif player == computer:
            print("Tied!")
        elif player < computer:
            if computer < 21:
                print("Computer wins")
            elif computer == 21:
                print("Computer has a Black jack! Computer wins!")
            else:
                print("Computer went over! You win!")
    elif player > 21:
        print("You went over! Computer wins")
def deal(card_list):
    return random.choice(card_list)
start_game = True
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
while start_game:
    player_score = 0
    computer_score = 0
    decision_1 = input("Do you want to play a game of black jack? Type 'y' or 'n': ")
    if decision_1.lower() == 'n':
        start_game = False
    elif decision_1.lower() == 'y':
        print(logo)
        player_cards = []
        computer_cards = []
        for i in range(0,2):
            player_cards.append(deal(cards))
            computer_cards.append(deal(cards))
        player_score = sum(player_cards)
        computer_score = sum(computer_cards)
        print(f"Your cards: {player_cards}, Current score: {player_score}")
        print(f"Computer's first card: {computer_cards[0]}")
        player_game = True
        while player_game:
            if player_score > 21 or computer_score == 21:
                player_game = False
            elif player_score < 21:
                decision_2 = input("Type 'y' to get another card, type 'n' to pass: ")
                if decision_2.lower() == 'y':
                    player_selection = deal(cards)
                    if player_selection == 11:
                        if player_selection+player_score > 21:
                            player_selection = 1
                    player_cards.append(player_selection)
                    player_score+=player_selection
                    print(f"Your cards: {player_cards}, Current score: {player_score}")
                    print(f"Computer's first card: {computer_cards[0]}")
                elif decision_2.lower() == 'n':
                    player_game = False
            elif player_score == 21:
                player_game = False
        computer_game = True
        while computer_game:
            if player_score == 21 or player_score > 21:
                computer_game = False
            else:
                if computer_score > 21:
                    computer_game = False
                elif computer_score < 21:
                    if computer_score < 17:
                        computer_selection = deal(cards)
                        if computer_selection == 11:
                            if computer_score+computer_selection > 21:
                                computer_selection = 1
                        computer_cards.append(computer_selection)
                        computer_score+=computer_selection
                    else:
                        computer_game = False
                elif computer_score == 21:
                    computer_game = False
        print(f"Your final hand: {player_cards}, Final score: {player_score}")
        print(f"Computer's final hand: {computer_cards}, Final score: {computer_score}")
        compare_score(player_score,computer_score)

