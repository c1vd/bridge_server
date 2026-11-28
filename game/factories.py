from game.classes import Card
from game.exceptions import CardSuitException, CostException


def create_card(cost: int, suit: int) -> Card:
    """Создает экземпляр класса Card

    Args:
        cost (int): стоимость карты 2-10 по своим значениям, 11 - J, 12 - Q, 13 - K, 14 - A
        suit (int): масть карты 0 - Clubs, 1 - Diamonds, 2 - Hearts, 3 - Spades

    Returns:
        Card | None: Card, или None в случае ошибки
    """
    if cost < 2:
        raise CostException()
    if cost > 14:
        raise CostException()
    if suit not in [0, 1, 2, 3]:
        raise CardSuitException()
    return Card(cost, suit)