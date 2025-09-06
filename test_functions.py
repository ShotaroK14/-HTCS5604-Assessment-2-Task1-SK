from unittest import TestCase

from functions import isValidPosition, isValidName, isAInt, isValidChoice, isValidInputNumber




class TestisAInt(TestCase):
    def test_isAInt(self):
        result = isAInt("10")
        self.assertEqual(result, True)
        result = isAInt("Ten")
        self.assertEqual(result, False)
        result = isAInt("24899123")
        self.assertEqual(result, True)
        result = isAInt("24899OneTwoThree")
        self.assertEqual(result, False)
        result = isAInt(500000)
        self.assertEqual(result, True)
        result = isAInt("500k")
        self.assertEqual(result, False)

class TestValidPosition(TestCase):
    def test_isValidPosition(self):
        result = isValidPosition("Forward")
        self.assertEqual(result,True)
        result = isValidPosition("Center")
        self.assertEqual(result,False)
        result = isValidPosition("GuArD")
        self.assertEqual(result,False)
        result = isValidPosition("Guard")
        self.assertEqual(result, True)
        result = isValidPosition("")
        self.assertEqual(result, False)

class TestValidName(TestCase):
    def test_isValidName(self):
        result = isValidName("Shotaro")
        self.assertEqual(result,True)
        result = isValidName("feouihfwoheofuhwefoiuhwefoiwhefioihwfeoifhgweoiehwe")
        self.assertEqual(result, False)
        result = isValidName("B")
        self.assertEqual(result, True)
        result = isValidName("Phurichacantchantarajornasdasd")
        self.assertEqual(result, True)
        result = isValidName("")
        self.assertEqual(result, False)


class TestisValidChoice(TestCase):
    def test_isValidChoice(self):
        result = isValidChoice("1")
        self.assertEqual(result, True)
        result = isValidChoice("10")
        self.assertEqual(result, False)
        result = isValidChoice(6)
        self.assertEqual(result, False)
        result = isValidChoice("Five")
        self.assertEqual(result, False)
        result = isValidChoice("4")
        self.assertEqual(result, True)
        result = isValidChoice("123456")
        self.assertEqual(result, False)

class TestisValidInputNumber(TestCase):
    def test_isValidInputNumber(self):
        result = isValidInputNumber(1,1,100)
        self.assertEqual(result, True)
        result = isValidInputNumber(1,50,100)
        self.assertEqual(result, False)
        result = isValidInputNumber(200000,1,200000)
        self.assertEqual(result, True)
        result = isValidInputNumber(100001,1,100000)
        self.assertEqual(result, False)
        result = isValidInputNumber(50,50,10)
        self.assertEqual(result, False)
        result = isValidInputNumber("100",100,100)
        self.assertEqual(result, True)
        result = isValidInputNumber("ten",100,100)
        self.assertEqual(result, False)
        #Returns error, but it should return False