import pytest
from BlackJackNew import deal_a_card_from_the_deck

cardA = {"card": "♣️A", "value": 11}
card2 = {"card": "♣️2", "value":  2}
card3 = {"card": "♣️3", "value":  3}
card10 = {"card": "♣️10", "value":  10}


class Test_deal_a_card_from_the_deck:

    def test_get_a_card_from_a_empty_deck_should_return_nothing(self):
        # Arrange
        deck = []

        # Act + Assert
        with pytest.raises(IndexError):
            deal_a_card_from_the_deck(deck)

    def test_get_a_card_from_a_deck_with_one_card_should_return_the_same_card(self):
        # Arrange
        deck = [cardA]

        # Act
        result = deal_a_card_from_the_deck(deck)

        # Assert
        assert result == cardA

    def test_get_a_card_from_a_deck_with_cards_should_return_a_card_and_remove_card_from_deck(self):
        # Arrange
        deck = [cardA, card2, card3, card10]

        # Act
        result = deal_a_card_from_the_deck(deck)

        # Assert
        assert deck.__contains__(result) == False
