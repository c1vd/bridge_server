import unittest

from game.classes import Trick
from game.factories import create_card


class TrickTest(unittest.TestCase):
    def test_put_card(self):
        t = Trick(0)
        c1 = create_card(3, 1)
        c2 = create_card(4, 1)
        c3 = create_card(5, 1)
        c4 = create_card(6, 1)
        t.put_card(c1)
        self.assertEqual(t.cards[0], c1)
        t.put_card(c2)
        self.assertEqual(t.cards[1], c2)
        t.put_card(c3)
        self.assertEqual(t.cards[2], c3)
        t.put_card(c4)
        self.assertEqual(t.cards[3], c4)

        self.assertEqual(t.cards[0], c1)
        self.assertEqual(t.cards[1], c2)
        self.assertEqual(t.cards[2], c3)
        self.assertEqual(t.cards[3], c4)


        t = Trick(1)
        c1 = create_card(3, 1)
        c2 = create_card(4, 1)
        c3 = create_card(5, 1)
        c4 = create_card(6, 1)
        t.put_card(c2)
        self.assertEqual(t.cards[1], c2)
        t.put_card(c3)
        self.assertEqual(t.cards[2], c3)
        t.put_card(c4)
        self.assertEqual(t.cards[3], c4)
        t.put_card(c1)
        self.assertEqual(t.cards[0], c1)

        self.assertEqual(t.cards[1], c2)
        self.assertEqual(t.cards[2], c3)
        self.assertEqual(t.cards[3], c4)
        self.assertEqual(t.cards[0], c1)


        t = Trick(2)
        c1 = create_card(3, 1)
        c2 = create_card(4, 1)
        c3 = create_card(5, 1)
        c4 = create_card(6, 1)
        t.put_card(c3)
        self.assertEqual(t.cards[2], c3)
        t.put_card(c4)
        self.assertEqual(t.cards[3], c4)
        t.put_card(c1)
        self.assertEqual(t.cards[0], c1)
        t.put_card(c2)
        self.assertEqual(t.cards[1], c2)

        self.assertEqual(t.cards[2], c3)
        self.assertEqual(t.cards[3], c4)
        self.assertEqual(t.cards[0], c1)
        self.assertEqual(t.cards[1], c2)


        t = Trick(3)
        c1 = create_card(3, 1)
        c2 = create_card(4, 1)
        c3 = create_card(5, 1)
        c4 = create_card(6, 1)
        t.put_card(c4)
        self.assertEqual(t.cards[3], c4)
        t.put_card(c1)
        self.assertEqual(t.cards[0], c1)
        t.put_card(c2)
        self.assertEqual(t.cards[1], c2)
        t.put_card(c3)
        self.assertEqual(t.cards[2], c3)

        self.assertEqual(t.cards[3], c4)
        self.assertEqual(t.cards[0], c1)
        self.assertEqual(t.cards[1], c2)
        self.assertEqual(t.cards[2], c3)
    def test_one_suit_winner(self):
        t = Trick(0)
        c1 = create_card(8, 1)
        c2 = create_card(10, 1)
        c3 = create_card(12, 1)
        c4 = create_card(14, 1)

        t.put_card(c1)
        t.put_card(c2)
        t.put_card(c3)
        t.put_card(c4)

        self.assertEqual(t.winner(0), 3)
        self.assertEqual(t.winner(1), 3)
        self.assertEqual(t.winner(2), 3)
        self.assertEqual(t.winner(3), 3)
        self.assertEqual(t.winner(4), 3)

        t = Trick(0)

        t.put_card(c2)
        t.put_card(c3)
        t.put_card(c4)
        t.put_card(c1)

        self.assertEqual(t.winner(0), 2)
        self.assertEqual(t.winner(1), 2)
        self.assertEqual(t.winner(2), 2)
        self.assertEqual(t.winner(3), 2)
        self.assertEqual(t.winner(4), 2)

        t = Trick(0)

        t.put_card(c3)
        t.put_card(c4)
        t.put_card(c1)
        t.put_card(c2)

        self.assertEqual(t.winner(0), 1)
        self.assertEqual(t.winner(1), 1)
        self.assertEqual(t.winner(2), 1)
        self.assertEqual(t.winner(3), 1)
        self.assertEqual(t.winner(4), 1)

        t = Trick(0)

        t.put_card(c4)
        t.put_card(c1)
        t.put_card(c2)
        t.put_card(c3)

        self.assertEqual(t.winner(0), 0)
        self.assertEqual(t.winner(1), 0)
        self.assertEqual(t.winner(2), 0)
        self.assertEqual(t.winner(3), 0)
        self.assertEqual(t.winner(4), 0)

        




        

if __name__ == "__main__":
    unittest.main()