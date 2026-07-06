import os
import sys
import unittest
from calendar import Calendar
from enum import auto



package_root = os.path.dirname(os.path.dirname(os.path.abspath(os.path.dirname(__file__))))
sys.path.insert(0, package_root)

import pyxb

from vantivsdk import *
import datetime

conf = utils.Configuration()


class MyTestCase(unittest.TestCase):

   def test_simple_Query_dpo(self):
        transaction = fields.queryDpoWalletBalance();
        transaction.id = "1234"
        response = online.request(transaction, conf)
        self.assertEqual('350', response['queryDpoWalletBalanceResponse']['response'])
        self.assertEqual('Generic Decline', response['queryDpoWalletBalanceResponse']['message'])

if __name__ == '__main__':
    unittest.main()
