import unittest
import os
import re

class TestDocumentation(unittest.TestCase):
    def test_readme_links(self):
        with open('README.md', 'r') as f:
            content = f.read()

        # Check if DOCUMENTATION.md link exists
        self.assertIn('[DOCUMENTATION.md](DOCUMENTATION.md)', content)

if __name__ == '__main__':
    unittest.main()
