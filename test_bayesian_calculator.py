"""
Unit tests for the Bayesian Calculator

Run with: python test_bayesian_calculator.py
Or with pytest: pytest test_bayesian_calculator.py
"""

import unittest
from bayesian_calculator import BayesianCalculator


class TestBayesianCalculator(unittest.TestCase):
    """Test cases for the BayesianCalculator class."""

    def setUp(self):
        """Set up test fixtures."""
        self.calc = BayesianCalculator(precision=6)

    def test_basic_bayes_theorem(self):
        """Test basic Bayes' theorem calculation."""
        # Medical test example
        posterior = self.calc.bayes_theorem(
            prior=0.01,
            likelihood=0.90,
            marginal=0.0585
        )
        self.assertAlmostEqual(posterior, 0.153846, places=5)

    def test_bayes_with_complement(self):
        """Test Bayes' theorem with automatic marginal calculation."""
        posterior = self.calc.bayes_theorem_with_complement(
            prior=0.01,
            likelihood=0.90,
            likelihood_complement=0.05
        )
        self.assertAlmostEqual(posterior, 0.153846, places=5)

    def test_marginal_probability(self):
        """Test marginal probability calculation."""
        marginal = self.calc.marginal_probability(
            prior=0.01,
            likelihood=0.90,
            likelihood_complement=0.05
        )
        self.assertAlmostEqual(marginal, 0.0585, places=4)

    def test_multiple_hypotheses(self):
        """Test calculations with multiple hypotheses."""
        priors = [0.25, 0.25, 0.50]
        likelihoods = [0.8, 0.5, 0.3]
        posteriors = self.calc.bayes_multiple_hypotheses(priors, likelihoods)

        # Check that posteriors sum to 1
        self.assertAlmostEqual(sum(posteriors), 1.0, places=6)

        # Check individual posteriors
        self.assertAlmostEqual(posteriors[0], 0.421053, places=5)
        self.assertAlmostEqual(posteriors[1], 0.263158, places=5)
        self.assertAlmostEqual(posteriors[2], 0.315789, places=5)

    def test_odds_to_probability(self):
        """Test odds to probability conversion."""
        # 3:1 odds should be 0.75 probability
        prob = self.calc.odds_to_probability(3)
        self.assertAlmostEqual(prob, 0.75, places=6)

        # 1:1 odds should be 0.5 probability
        prob = self.calc.odds_to_probability(1)
        self.assertAlmostEqual(prob, 0.5, places=6)

    def test_probability_to_odds(self):
        """Test probability to odds conversion."""
        # 0.75 probability should be 3:1 odds
        odds = self.calc.probability_to_odds(0.75)
        self.assertAlmostEqual(odds, 3.0, places=6)

        # 0.5 probability should be 1:1 odds
        odds = self.calc.probability_to_odds(0.5)
        self.assertAlmostEqual(odds, 1.0, places=6)

    def test_bayes_factor(self):
        """Test Bayes factor calculation."""
        bf = self.calc.bayes_factor(0.9, 0.3)
        self.assertAlmostEqual(bf, 3.0, places=6)

    def test_sequential_update(self):
        """Test sequential Bayesian updates."""
        posteriors = self.calc.sequential_update(
            initial_prior=0.5,
            likelihoods=[0.8, 0.9],
            likelihood_complements=[0.2, 0.3]
        )

        self.assertEqual(len(posteriors), 2)
        self.assertAlmostEqual(posteriors[0], 0.8, places=6)
        self.assertAlmostEqual(posteriors[1], 0.923077, places=5)

    def test_validation_probability_range(self):
        """Test that probabilities must be in [0, 1]."""
        with self.assertRaises(ValueError):
            self.calc.bayes_theorem(prior=-0.1, likelihood=0.5, marginal=0.5)

        with self.assertRaises(ValueError):
            self.calc.bayes_theorem(prior=1.5, likelihood=0.5, marginal=0.5)

    def test_validation_zero_marginal(self):
        """Test that marginal probability cannot be zero."""
        with self.assertRaises(ValueError):
            self.calc.bayes_theorem(prior=0.5, likelihood=0.5, marginal=0.0)

    def test_validation_priors_sum(self):
        """Test that priors must sum to 1 for multiple hypotheses."""
        priors = [0.3, 0.3, 0.3]  # Sum to 0.9, not 1.0
        likelihoods = [0.5, 0.5, 0.5]

        with self.assertRaises(ValueError):
            self.calc.bayes_multiple_hypotheses(priors, likelihoods)

    def test_validation_list_lengths(self):
        """Test that lists must have same length for multiple hypotheses."""
        priors = [0.5, 0.5]
        likelihoods = [0.5, 0.5, 0.5]

        with self.assertRaises(ValueError):
            self.calc.bayes_multiple_hypotheses(priors, likelihoods)

    def test_format_result(self):
        """Test probability formatting."""
        formatted = self.calc.format_result(0.12345, as_percentage=False, decimal_places=4)
        self.assertEqual(formatted, "0.1235")

        formatted = self.calc.format_result(0.12345, as_percentage=True, decimal_places=2)
        self.assertEqual(formatted, "12.35%")

    def test_monty_hall_problem(self):
        """Test the famous Monty Hall problem."""
        # After host opens a door showing a goat, compare staying vs switching
        # We normalize the two remaining doors (1 and 2)
        priors = [0.5, 0.5]  # Door 1 vs Door 2 (normalized after door 3 is eliminated)
        likelihoods = [1/2, 1]  # Host's choice probabilities
        posteriors = self.calc.bayes_multiple_hypotheses(priors, likelihoods)

        # Switching (door 2) should have 2/3 probability
        self.assertAlmostEqual(posteriors[1], 2/3, places=5)

    def test_medical_diagnosis_realistic(self):
        """Test a realistic medical diagnosis scenario."""
        # Rare disease: 0.1% prevalence
        # Test: 99% sensitive, 2% false positive rate
        posterior = self.calc.bayes_theorem_with_complement(
            prior=0.001,
            likelihood=0.99,
            likelihood_complement=0.02
        )

        # Despite high test accuracy, low base rate means
        # positive test only ~4.7% chance of disease
        self.assertAlmostEqual(posterior, 0.04721, places=4)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""

    def setUp(self):
        """Set up test fixtures."""
        self.calc = BayesianCalculator()

    def test_zero_probability(self):
        """Test with zero probabilities."""
        posterior = self.calc.bayes_theorem(
            prior=0.0,
            likelihood=0.5,
            marginal=0.5
        )
        self.assertEqual(posterior, 0.0)

    def test_certainty(self):
        """Test with probability of 1."""
        posterior = self.calc.bayes_theorem(
            prior=1.0,
            likelihood=1.0,
            marginal=1.0
        )
        self.assertEqual(posterior, 1.0)

    def test_probability_one_to_odds(self):
        """Test that probability of 1 cannot be converted to odds."""
        with self.assertRaises(ValueError):
            self.calc.probability_to_odds(1.0)

    def test_negative_odds(self):
        """Test that negative odds are rejected."""
        with self.assertRaises(ValueError):
            self.calc.odds_to_probability(-1.0)


def run_tests():
    """Run all tests and display results."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestBayesianCalculator))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Print summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("=" * 70)

    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
