import unittest
from main import evaluate
class Tests(unittest.TestCase):
 def test_gap(self):self.assertEqual(evaluate([{'group':'A','selected':1},{'group':'B','selected':0}])['demographic_parity_gap'],1)
if __name__=='__main__':unittest.main()
