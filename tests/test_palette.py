import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from palette import palette
class T(unittest.TestCase):
 def test_analogous(self):self.assertEqual(len(palette('#0EA5E9')),5)
 def test_triadic(self):self.assertEqual(len(palette('#FF0000','triadic')),3)
if __name__=='__main__':unittest.main()
