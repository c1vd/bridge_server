import unittest

from game.classes import Contract


class ContractTest(unittest.TestCase):
    # EXACT

    def test_exact_partscore_undoubled_not_vul(self):
        self.assertEqual(Contract(1, 1, 0, False).process_cost(7), 70)
        self.assertEqual(Contract(2, 0, 0, False).process_cost(8), 90)
        self.assertEqual(Contract(3, 1, 0, False).process_cost(9), 110)
        self.assertEqual(Contract(4, 0, 0, False).process_cost(10), 130)

    def test_exact_partscore_undoubled_vul(self):
        self.assertEqual(Contract(1, 1, 0, True).process_cost(7), 70)
        self.assertEqual(Contract(2, 0, 0, True).process_cost(8), 90)
        self.assertEqual(Contract(3, 1, 0, True).process_cost(9), 110)
        self.assertEqual(Contract(4, 0, 0, True).process_cost(10), 130)

    def test_exact_game_undoubled_not_vul(self):
        self.assertEqual(Contract(3, 4, 0, False).process_cost(9), 400)
        self.assertEqual(Contract(4, 2, 0, False).process_cost(10), 420)
        self.assertEqual(Contract(4, 4, 0, False).process_cost(10), 430)
        self.assertEqual(Contract(5, 1, 0, False).process_cost(11), 400)

    def test_exact_game_undoubled_vul(self):
        self.assertEqual(Contract(3, 4, 0, True).process_cost(9), 600)
        self.assertEqual(Contract(4, 2, 0, True).process_cost(10), 620)
        self.assertEqual(Contract(4, 4, 0, True).process_cost(10), 630)
        self.assertEqual(Contract(5, 1, 0, True).process_cost(11), 600)

    # OVERTRICKS

    # UNDERTRICKS

    def test_undertricks_undoubled_not_vul(self):
        self.assertEqual(Contract(1, 1, double=0, vul=False).process_cost(6), -50)
        self.assertEqual(Contract(2, 1, double=0, vul=False).process_cost(5), -150)
        self.assertEqual(Contract(7, 1, double=0, vul=False).process_cost(0), -650)

    def test_undertricks_undoubled_vul(self):
        self.assertEqual(Contract(1, 1, double=0, vul=True).process_cost(6), -100)
        self.assertEqual(Contract(2, 1, double=0, vul=True).process_cost(5), -300)
        self.assertEqual(Contract(7, 1, double=0, vul=True).process_cost(0), -1300)

    def test_undertricks_doubled_not_vul(self):
        self.assertEqual(Contract(1, 1, double=1, vul=False).process_cost(6), -100)
        self.assertEqual(Contract(2, 1, double=1, vul=False).process_cost(5), -500)
        self.assertEqual(Contract(7, 1, double=1, vul=False).process_cost(0), -3500)

    def test_undertricks_doubled_vul(self):
        self.assertEqual(Contract(1, 1, double=1, vul=True).process_cost(6), -200)
        self.assertEqual(Contract(2, 1, double=1, vul=True).process_cost(5), -800)
        self.assertEqual(Contract(7, 1, double=1, vul=True).process_cost(0), -3800)

    def test_undertricks_redoubled_not_vul(self):
        self.assertEqual(Contract(1, 1, double=2, vul=False).process_cost(6), -200)
        self.assertEqual(Contract(2, 1, double=2, vul=False).process_cost(5), -1000)
        self.assertEqual(Contract(7, 1, double=2, vul=False).process_cost(0), -7000)

    def test_undertricks_redoubled_vul(self):
        self.assertEqual(Contract(1, 1, double=2, vul=True).process_cost(6), -400)
        self.assertEqual(Contract(2, 1, double=2, vul=True).process_cost(5), -1600)
        self.assertEqual(Contract(7, 1, double=2, vul=True).process_cost(0), -7600)


if __name__ == "__main__":
    unittest.main()
