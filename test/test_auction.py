import unittest

from game.classes import Auction, BidContract, Double, Pass, Redouble
from game.exceptions import BiddingException


class AuctionTest(unittest.TestCase):
    def test_is_end(self):
        a = Auction()
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), True)

        a = Auction()
        self.assertEqual(a.is_end(), False)
        a.bid(BidContract(1, 1))
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), True)

        a = Auction()
        self.assertEqual(a.is_end(), False)
        a.bid(BidContract(1, 1))
        self.assertEqual(a.is_end(), False)
        a.bid(Double())
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), False)
        a.bid(Pass())
        self.assertEqual(a.is_end(), True)

    def test_bid(self):
        a = Auction()
        self.assertRaises(BiddingException, lambda: a.bid(Double()))
        a.bid(BidContract(1, 1))
        a.bid(Double())
        a.bid(Redouble())
        self.assertRaises(BiddingException, lambda: a.bid(Double()))
        a.bid(BidContract(2, 1))
        self.assertRaises(BiddingException, lambda: a.bid(BidContract(2, 0)))
        self.assertRaises(BiddingException, lambda: a.bid(BidContract(2, 1)))
        self.assertRaises(BiddingException, lambda: a.bid(BidContract(1, 0)))
        self.assertRaises(BiddingException, lambda: a.bid(BidContract(1, 1)))
        self.assertRaises(BiddingException, lambda: a.bid(BidContract(1, 2)))
        self.assertRaises(BiddingException, lambda: a.bid(BidContract(1, 3)))
        self.assertRaises(BiddingException, lambda: a.bid(BidContract(1, 4)))
        a.bid(BidContract(2, 3))
        self.assertRaises(BiddingException, lambda: a.bid(BidContract(7, 5)))
        self.assertRaises(BiddingException, lambda: a.bid(BidContract(8, 1)))
