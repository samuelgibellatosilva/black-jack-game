from BlackJackNew import ace_rule

cardA = {"card": "♣️A", "value": 11}
card2 = {"card": "♣️2", "value":  2}
card3 = {"card": "♣️3", "value":  3}
card10 = {"card": "♣️10", "value":  10}

class Test_ace_rule:

    def test_ace_rule_hand_with_no_ace_should_not_change_the_value(self):
        # Arrange
        value = 18
        hand = [card2, card3]
        expected = 18

        # Act
        result = ace_rule(value, hand)

        # Assert
        assert result == expected

    def test_ace_rule_hand_with_ace_but_not_busted_should_not_change_the_value(self):
        # Arrange
        value = 14
        hand = [cardA, card3]
        expected = 14

        # Act
        result = ace_rule(value, hand)

        # Assert
        assert result == expected

    def test_ace_rule_hand_with_ace_busted_should_change_the_value(self):
        # Arrange
        value = 24
        hand = [cardA, card3, card10]
        expected = 14

        # Act
        result = ace_rule(value, hand)

        # Assert
        assert result == expected
