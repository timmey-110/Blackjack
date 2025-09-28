# Oluwatimilehin Shodipe
# CSC 110 - Blackjack Project - Spring 2025

import random

def createDeck():
    faces = ['A','2','3','4','5','6','7','8','9','T','J','Q','K']
    suits = ['D','C','S','H']
    return [face + suit for face in faces for suit in suits]

def dealCard(deck):
    # draw a random card from the current deck
    if not deck:
        deck[:] = createDeck()
    card = random.choice(deck)
    deck.remove(card)
    return card, deck

def computeValue(hand):
    total, aces = 0, 0
    for c in hand:
        face = c[0]
        if face == 'A':
            aces += 1
            total += 1
        elif face in ['T','J','Q','K']:
            total += 10
        else:
            total += int(face)
    # try upgrading one ace to 11 if it doesn't bust
    if aces and total + 10 <= 21:
        total += 10
    return total

def allHandValues(hand):
    base = 0
    aces = 0
    for c in hand:
        face = c[0]
        if face == 'A':
            aces += 1
            base += 1   # start all aces as 1
        elif face in ['T','J','Q','K']:
            base += 10
        else:
            base += int(face)

    # Each ace can optionally contribute +10 more (turn 1 into 11)
    raw_vals = {base + 10*i for i in range(aces + 1)}
    non_bust = sorted(v for v in raw_vals if v <= 21)
    if non_bust:
        return non_bust
    # if all bust, show the smallest (closest to 21)
    return [min(raw_vals)]

def showPlayerValue(hand):
    vals = allHandValues(hand)
    if len(vals) > 1:
        # number of aces counted as 11 is len(vals)-1, but we’ll just list values
        return f"Your current hand value is:  {' or '.join(str(v) for v in vals)}"
    else:
        return f"Your current hand value is:  {vals[0]}"

def ask_choice(prompt, valid):
    while True:
        ans = input(prompt).strip().upper()
        if ans in valid:
            return ans
        # reprompt silently on bad input to keep code simple

def main(seedValue):
    random.seed(seedValue)
    deck = createDeck()
    score = 0
    play = 'Y'

    while play == 'Y':
        # keep enough cards for a round; recreate if too few
        if len(deck) < 10:
            deck = createDeck()

        # initial deal (player then dealer, 2 cards each)
        ph, dh = [], []
        for _ in range(2):
            card, deck = dealCard(deck); ph.append(card)
            card, deck = dealCard(deck); dh.append(card)

        pv = computeValue(ph)
        dv = computeValue(dh)

        print(f"Your hand is:  {' '.join(ph)}")
        print(f"Dealer is showing:  {dh[1]}")
        print(showPlayerValue(ph))

        # Check for natural blackjacks
        player_blackjack = (pv == 21)
        dealer_blackjack = (dv == 21)

        if player_blackjack and dealer_blackjack:
            print(f"Dealer hand is:  {' '.join(dh)}")
            print("Dealer has BLACK JACK")
            print("You tied with the dealer (push). Your score for this round is 0")
            print(f"Your total score is:  {score}")
            print()
            print()
        elif player_blackjack:
                print(f"Your total score is:  {score}")
            print("You have BLACK JACK!!")
                score += 2
            print()
        else:
            # Player turn
                if choice == 'H':
                    card, deck = dealCard(deck); ph.append(card)
                    print(f"Dealer is showing:  {dh[1]}")
                    print(showPlayerValue(ph))
                    if pv > 21:
                        print("You have busted - too bad")
                        print("You busted, your score for this round is -1")
                        score -= 1
                        print(f"Your total score is:  {score}")
                        print()
                        break
                else:  # 'S'
                    break

            # If player busted, skip dealer
            if computeValue(ph) <= 21:
                # Dealer reveal and turn
                dv = computeValue(dh)
                print()
                print(f"Dealer hand is:  {' '.join(dh)}")
                print(f"Dealer hand value is:  {dv}")

                # Dealer hits until 17 or more (stand on soft 17)
                while dv < 17:
                    card, deck = dealCard(deck); dh.append(card)
                    dv = computeValue(dh)
                    print(f"Dealer hits:  {' '.join(dh)} (value {dv})")

                # Resolve round
                if dv > 21:
                    print("Dealer BUSTS")
                    print("Dealer busted, your score for this round is 1")
                    score += 1
                else:
                    pv = computeValue(ph)
                    if dv > pv:
                        print("The dealer beat your hand, so your score for this round is -1")
                        score -= 1
                    elif dv < pv:
                        print("You beat the dealer, your score for this round is 1")
                        score += 1
                    else:
                        print("You tied with the dealer (push). Your score for this round is 0")

                print(f"Your total score is:  {score}")
                print()

        # Ask to play again
        play = ask_choice("Play again?  Y or N:  ", {'Y','N'})
        if play != 'Y':
            print("Thanks for playing, good-bye...")


                    print(f"Your hand is:  {' '.join(ph)}")
                    pv = computeValue(ph)
            while True:
                choice = ask_choice("Type H to hit or S to stay: ", {'H', 'S'})
            print(f"Your total score is:  {score}")
                print("BLACK JACK yields a score of 2")
        elif dealer_blackjack:
            print("Dealer has BLACK JACK")
            score -= 1
            print(f"Dealer hand is:  {' '.join(dh)}")
                print()
            print(f"Dealer hand is:  {' '.join(dh)}")
                print("Dealer does not have BLACK JACK")
            if dealer_blackjack:
            else:
                print("You tied with the dealer (push). Your score for this round is 0")

