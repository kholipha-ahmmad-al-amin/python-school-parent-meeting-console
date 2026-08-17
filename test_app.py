import unittest
from app import Console
class Tests(unittest.TestCase):
 def test_lifecycle(self):
  c=Console(2);self.assertTrue(c.create("i1","u1",3));self.assertFalse(c.create("i1","u1",3));self.assertTrue(c.close("i1"));self.assertTrue(c.reopen("i1"));self.assertEqual(c.items["i1"].status,"OPEN")
 def test_validation_capacity(self):
  c=Console(1);self.assertFalse(c.create("","u"));self.assertFalse(c.create("i","",1));self.assertTrue(c.create("i","u"));self.assertFalse(c.create("j","u"))
if __name__=="__main__":unittest.main()
