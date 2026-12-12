# test_smartmintai.py
"""
Tests for SmartMintAI module.
"""

import unittest
from smartmintai import SmartMintAI

class TestSmartMintAI(unittest.TestCase):
    """Test cases for SmartMintAI class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SmartMintAI()
        self.assertIsInstance(instance, SmartMintAI)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SmartMintAI()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
