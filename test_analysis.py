import unittest
import pandas as pd
from analytics.model import analyze, demo, validate, rules


class Commerce(unittest.TestCase):
    def test_demo(self):
        result = analyze(None)
        self.assertEqual(sum(v for _,v in result["charts"][0][2]),473)
        self.assertEqual(result["tables"][1][2][-1][-1],"—")

    def test_invalid(self):
        data = demo().iloc[[0,0]]
        with self.assertRaises(ValueError):
            validate(data)
        with self.assertRaises(ValueError):
            validate(data.iloc[:1].assign(quantity=-1))

    def test_support(self):
        data = pd.DataFrame([(i,p) for i in range(10) for p in ("AB" if i<5 else "C")],
                            columns=["order_id","product"])
        self.assertEqual(rules(data)[0],["A","B",5,50,100,2])
