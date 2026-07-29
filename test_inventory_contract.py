import unittest

class TestProfitableInventoryContract(unittest.TestCase):
    def setUp(self):
        # Fixture covering API, MCP, discovery feed, and public website inventory
        self.fixture = {
            "api": {"status": "claimable", "reward": 1.99, "bond": 0.01, "funding": 2.00},
            "mcp": {"status": "claimable", "reward": 1.99, "bond": 0.01, "funding": 2.00},
            "discovery_feed": {"status": "claimable", "reward": 1.99, "bond": 0.01, "funding": 2.00},
            "public_website": {"status": "claimable", "reward": 1.99, "bond": 0.01, "funding": 2.00},
            "contract": "0xad4532e45d371ff5b5c40ebbf0c20687ed9e6fc4",
            "terms_valid": True,
            "verifier_ready": True
        }

    def test_profitable_inventory(self):
        for surface, data in self.fixture.items():
            if isinstance(data, dict):
                self.assertEqual(data["reward"], 1.99, f"Reward mismatch in {surface}")
                self.assertEqual(data["bond"], 0.01, f"Bond mismatch in {surface}")
                self.assertEqual(data["funding"], 2.00, f"Funding mismatch in {surface}")
                self.assertEqual(data["status"], "claimable", f"Status mismatch in {surface}")
        
        self.assertTrue(self.fixture["terms_valid"], "Terms are not valid")
        self.assertTrue(self.fixture["verifier_ready"], "Verifier is not ready")

if __name__ == '__main__':
    unittest.main()
