import unittest
from src.my_cli_app.agents.phase1_agent import TravelInspirationAgent

class TestPhase1Agent(unittest.TestCase):
    def test_run_agent(self):
        """
        Tests that the TravelInspirationAgent returns a suggestion.
        """
        agent = TravelInspirationAgent()
        interest = "beach"
        result = agent.run(interest=interest)
        
        # Check that the result is a non-empty string
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)

        # Check for a specific known suggestion
        self.assertIn("Maldives", result)

    def test_unknown_interest(self):
        """
        Tests the agent's behavior with an unknown interest.
        """
        agent = TravelInspirationAgent()
        interest = "something_unknown"
        result = agent.run(interest=interest)

        # Check for the fallback message
        self.assertIn("mystery trip", result)


if __name__ == '__main__':
    unittest.main()
