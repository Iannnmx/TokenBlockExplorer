# test_tokenblockexplorer.py
"""
Tests for TokenBlockExplorer module.
"""

import unittest
from tokenblockexplorer import TokenBlockExplorer

class TestTokenBlockExplorer(unittest.TestCase):
    """Test cases for TokenBlockExplorer class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = TokenBlockExplorer()
        self.assertIsInstance(instance, TokenBlockExplorer)
        
    def test_run_method(self):
        """Test the run method."""
        instance = TokenBlockExplorer()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
