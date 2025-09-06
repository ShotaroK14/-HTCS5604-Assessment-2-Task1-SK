from unittest import TestCase

from functions import isValidPosition, isValidName


class Test(TestCase):
    def test_connect_to_db(self):
        self.fail()


class Test(TestCase):
    def test_is_valid_choice(self):
        self.fail()

class Test_ValidPosition(TestCase):
    def isValidPosition(self):
        result = isValidPosition("Forward")
        self.assertEqual(result,True)
        # True
        result = isValidPosition("Center")
        self.assertEqual(result,True)
        #Should give False since centre is misspelled.

class Test_ValidName(TestCase):
    def isValidName(self):
        result = isValidName("Shotaro")
        self.assertEqual(result,True)
        result = isValidName("feouihfwoheofuhwefoiuhwefoiwhefioihwfeoifhgweoiehwe")
        self.assertEqual(result, "True")
        result = isValidName("B")
        self.assertEqual(result, "True")
        result = isValidName("Phurichacantchantarajorn")
        self.assertEqual(result, "True")
