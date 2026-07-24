
import random
import sys

def get_deck():
    return [ {"card": "♣️A", "value": 11}, {"card": "♣️2", "value":  2}, {"card": "♣️3", "value":  3},
             {"card": "♣️4", "value":  4}, {"card": "♣️5", "value":  5}, {"card": "♣️6", "value":  6},
             {"card": "♣️7", "value":  7}, {"card": "♣️8", "value":  8}, {"card": "♣️9", "value":  9},
             {"card": "♣️10","value": 10}, {"card": "♣️J", "value": 10}, {"card": "♣️Q", "value": 10},
             {"card": "♣️K", "value": 10},

             {"card": "♦️A", "value": 11}, {"card": "♦️2", "value":  2}, {"card": "♦️3", "value":  3},
             {"card": "♦️4", "value":  4}, {"card": "♦️5", "value":  5}, {"card": "♦️6", "value":  6},
             {"card": "♦️7", "value":  7}, {"card": "♦️8", "value":  8}, {"card": "♦️9", "value":  9},
             {"card": "♦️10","value": 10}, {"card": "♦️J", "value": 10}, {"card": "♦️Q", "value": 10},
             {"card": "♦️K", "value": 10},

             {"card": "♠️A", "value": 11}, {"card": "♠️2", "value":  2}, {"card": "♠️3", "value":  3},
             {"card": "♠️4", "value":  4}, {"card": "♠️5", "value":  5}, {"card": "♠️6", "value":  6},
             {"card": "♠️7", "value":  7}, {"card": "♠️8", "value":  8}, {"card": "♠️9", "value":  9},
             {"card": "♠️10","value": 10}, {"card": "♠️J", "value": 10}, {"card": "♠️Q", "value": 10},
             {"card": "♠️K", "value": 10},

             {"card": "♥️A", "value": 11}, {"card": "♥️2", "value":  2}, {"card": "♥️3", "value":  3},
             {"card": "♥️4", "value":  4}, {"card": "♥️5", "value":  5}, {"card": "♥️6", "value":  6},
             {"card": "♥️7", "value":  7}, {"card": "♥️8", "value":  8}, {"card": "♥️9", "value":  9},
             {"card": "♥️10","value": 10}, {"card": "♥️J", "value": 10}, {"card": "♥️Q", "value": 10},
             {"card": "♥️K", "value": 10}
          ]

def deal_a_card_from_the_deck(deck):
    card = random.choice(deck)
    deck.remove(card)
    return card

def add_card_to_hand(hand, card):
    hand.append(card)

def show_hand(hand):
    ret = ""
    for x in range (0, len(hand)):
        ret += hand[x]["card"] + " "
    return ret

def execute_player_playing(hand, decks):
    while True:
        choice = give_player_a_choice()
        if choice == "QUIT":
            sys.exit()

        elif choice == "HIT":
            add_card_to_hand(hand, deal_a_card_from_the_deck(decks))
            show_hand_status(hand, "Player")

            if check_busted(calculate_hand(hand)):
                return False

        elif choice == "DOUBLE DOWN":
            add_card_to_hand(hand, deal_a_card_from_the_deck(decks))
            return choice

        elif choice == "STAY":
            return choice


def give_player_a_choice():
    while True:
        decision = input("Would you like to 'HIT', 'STAY', 'DOUBLE DOWN' or 'QUIT' (Type your choice):").upper()
        if decision in ["HIT", "STAY", "QUIT", "DOUBLE DOWN"]:
            return decision
        else:
            print("That command is not valid")


def show_hand_status(hand, who):
    print(f"{who} hand: {show_hand(hand)}   Total value: {calculate_hand(hand)}")

def calculate_hand(hand):
    value = 0
    for x in range(0, len(hand)):
        value += hand[x]["value"]
    result = int(ace_rule(value, hand))
    return result

def ace_rule(value, hand):
    if (value > 21) and (any("A" in card["card"] for card in hand)):
        number_of_aces = sum("A" in card["card"] for card in hand)
        for aces in range(0, number_of_aces):
            new_value = value - 10
            if new_value < 21:
                return new_value
            else:
                continue
    else:
        return value

def check_busted(hand_value):
    if hand_value > 21:
        return True
    else:
        return False

def dealers_turn():
    if 17 >= calculate_hand(dealer_hand):
        hit = True
        while hit:
            add_card_to_hand(dealer_hand, deal_a_card_from_the_deck(deck))
            show_hand_status(dealer_hand, "Dealer")

            if check_busted(calculate_hand(dealer_hand)):
                hit = False

            elif calculate_hand(dealer_hand) <= 17:
                hit = True

def someone_wins(person_value, person_2_value):
    if person_value > person_2_value:
        return True
    else:
        return False

def player_became_bankrupt():
    global player_chips
    if player_chips <= 0:
        print("You ran out of money!")
        print("Thanks for playing")
        sys.exit()

def give_player_chance_to_player_again():
    while True:
        chooses_to_continue_or_not = input("Thanks for playing, would you like to play again ('Yes' or 'No')").upper()
        if (chooses_to_continue_or_not != "YES") and (chooses_to_continue_or_not != "NO"):
            print("Sorry, that's an invalid command")
            continue
        elif chooses_to_continue_or_not == "NO":
            print("Thanks for playing")
            sys.exit()
        else:
            return False
    print()

def show_result(hand,multiplier):
    print()
    print("----------------------RESULTS----------------------")
    show_hand_status(hand, "Player")
    show_hand_status(dealer_hand, "Dealer")

    if check_busted(calculate_hand(dealer_hand)):
        print("Dealer busted, you win")
        player_wins_money(bet, multiplier)

    elif check_busted(calculate_hand(hand)):
        print("You busted, dealer wins")
        player_loses_money(bet, multiplier)

    elif someone_wins(calculate_hand(hand), calculate_hand(dealer_hand)):
        print("You win")
        player_wins_money(bet, multiplier)

    elif someone_wins(calculate_hand(dealer_hand), calculate_hand(hand)):
        print("You lose")
        player_loses_money(bet, multiplier)

    elif calculate_hand(dealer_hand) == calculate_hand(hand):
        print("Its a tie")
        print("You earned nothing")

def player_places_a_bet(player_chips):
    while True:
        choose_your_bet = input("How much would you like to bet?")
        try:
            int(choose_your_bet)
        except:
            print("That is not a number")
            print("Please try again")
            continue
        if int(choose_your_bet) > player_chips:
            print("You dont have that many chips")
            continue
        else:
            return choose_your_bet

def player_wins_money(bet, multiplier):
    global player_chips
    player_chips += (bet * multiplier)
    print(f"You now own {player_chips} chips")
    return player_chips

def player_loses_money(bet, multiplier):
    global player_chips
    player_chips -= (bet * multiplier)
    print(f"You now own {player_chips} chips")
    return player_chips

def ask_if_want_to_split():
    if player_hand[0]["value"] == player_hand[1]["value"]:
        while True:
            player_chooses_to_split = input("Would you like to split? (Yes or No)").upper()
            if player_chooses_to_split == "YES":
                return True
            elif player_chooses_to_split == "NO":
                return False
            else:
                print("Sorry thats not a valid command")
                continue

def split_cards(player_hand, number):
    pile = []
    position = number
    pile.append(player_hand[position])
    return pile

def hand_round(hand):
    players_choice = execute_player_playing(hand, deck)
    if players_choice == "STAY":
        dealers_turn_then_show_results(hand, multiplier=1)
    elif players_choice == "DOUBLE DOWN":
        dealers_turn_then_show_results(hand, multiplier=2)


def black_jack_rule(hand):
    if calculate_hand(hand) == 21 and calculate_hand(dealer_hand) != 21:
        print("BLACKJACK!")
        print("You win")
        player_wins_money(bet, 1.5)
        return True
    else:
        return False

def dealers_turn_then_show_results(hand, multiplier):
    dealers_turn()
    show_result(hand, multiplier)
    player_became_bankrupt()
    print()




player_chips = 5

if __name__ == "__main__":

    running = True

    while running:

        deck = get_deck()
        player_hand = []
        dealer_hand = []

        for _ in range (0,2):
            add_card_to_hand(player_hand, deal_a_card_from_the_deck(deck))
            add_card_to_hand(dealer_hand, deal_a_card_from_the_deck(deck))

        print("Welcome to BlackJack")
        print(f"Your chips: {player_chips}")
        bet = int(player_places_a_bet(player_chips))
        show_hand_status(player_hand, "Player")
        print(f"Dealer hand: {dealer_hand[0]["card"]} and 1 facing down")

        if black_jack_rule(player_hand):
            give_player_chance_to_player_again()
            print()

        elif ask_if_want_to_split():
            pile_1 = split_cards(player_hand, 0)
            pile_2 = split_cards(player_hand, 1)
            print("For your first pile")
            hand_round(pile_1)
            print("For your second pile")
            hand_round(pile_2)
            give_player_chance_to_player_again()
            print()

        else:
            hand_round(player_hand)
            give_player_chance_to_player_again()
            print()
# learn about git