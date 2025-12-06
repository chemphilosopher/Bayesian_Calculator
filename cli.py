#!/usr/bin/env python3
"""
Interactive CLI for Bayesian Calculator

Provides a user-friendly command-line interface for performing Bayesian calculations.
"""

import sys
from typing import Optional, List
from bayesian_calculator import BayesianCalculator


class BayesianCLI:
    """Interactive command-line interface for Bayesian calculations."""

    def __init__(self):
        """Initialize the CLI with a calculator instance."""
        self.calculator = BayesianCalculator(precision=6)
        self.running = True

    def run(self):
        """Main loop for the CLI."""
        self.print_header()

        while self.running:
            self.print_menu()
            choice = self.get_input("\nEnter your choice (1-8): ")

            if choice == "1":
                self.basic_bayes_theorem()
            elif choice == "2":
                self.bayes_with_complement()
            elif choice == "3":
                self.multiple_hypotheses()
            elif choice == "4":
                self.sequential_update()
            elif choice == "5":
                self.probability_odds_conversion()
            elif choice == "6":
                self.bayes_factor_calculation()
            elif choice == "7":
                self.show_examples()
            elif choice == "8":
                self.running = False
                print("\nThank you for using Bayesian Calculator!")
            else:
                print("\nInvalid choice. Please try again.")

    def print_header(self):
        """Print the application header."""
        print("\n" + "=" * 70)
        print(" " * 20 + "BAYESIAN CALCULATOR")
        print("=" * 70)
        print("\nPerform Bayesian probability calculations with ease!")

    def print_menu(self):
        """Print the main menu."""
        print("\n" + "-" * 70)
        print("MAIN MENU")
        print("-" * 70)
        print("1. Basic Bayes' Theorem (with known marginal)")
        print("2. Bayes' Theorem (auto-calculate marginal)")
        print("3. Multiple Hypotheses")
        print("4. Sequential Bayesian Update")
        print("5. Probability/Odds Conversion")
        print("6. Bayes Factor")
        print("7. Show Examples")
        print("8. Exit")

    def basic_bayes_theorem(self):
        """Calculate using basic Bayes' theorem."""
        print("\n" + "=" * 70)
        print("BASIC BAYES' THEOREM")
        print("=" * 70)
        print("\nFormula: P(A|B) = P(B|A) × P(A) / P(B)")
        print("\nYou can enter probabilities as decimals (0.5) or percentages (50%)")

        try:
            prior = self.get_probability("\nEnter P(A) - Prior probability: ")
            likelihood = self.get_probability("Enter P(B|A) - Likelihood: ")
            marginal = self.get_probability("Enter P(B) - Marginal probability: ")

            posterior = self.calculator.bayes_theorem(prior, likelihood, marginal)

            print("\n" + "-" * 70)
            print("RESULT")
            print("-" * 70)
            print(f"P(A|B) = {self.calculator.format_result(posterior)}")
            print(f"P(A|B) = {self.calculator.format_result(posterior, as_percentage=True, decimal_places=2)}")
            print("-" * 70)

        except ValueError as e:
            print(f"\nError: {e}")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")

    def bayes_with_complement(self):
        """Calculate Bayes' theorem with automatic marginal calculation."""
        print("\n" + "=" * 70)
        print("BAYES' THEOREM (AUTO-CALCULATE MARGINAL)")
        print("=" * 70)
        print("\nFormula: P(A|B) = P(B|A) × P(A) / [P(B|A)×P(A) + P(B|~A)×P(~A)]")
        print("\nYou can enter probabilities as decimals (0.5) or percentages (50%)")

        try:
            prior = self.get_probability("\nEnter P(A) - Prior probability: ")
            likelihood = self.get_probability("Enter P(B|A) - Likelihood given A: ")
            likelihood_comp = self.get_probability("Enter P(B|~A) - Likelihood given NOT A: ")

            marginal = self.calculator.marginal_probability(prior, likelihood, likelihood_comp)
            posterior = self.calculator.bayes_theorem_with_complement(
                prior, likelihood, likelihood_comp
            )

            print("\n" + "-" * 70)
            print("RESULTS")
            print("-" * 70)
            print(f"P(B) - Marginal = {self.calculator.format_result(marginal, as_percentage=True, decimal_places=2)}")
            print(f"P(A|B) - Posterior = {self.calculator.format_result(posterior)}")
            print(f"P(A|B) - Posterior = {self.calculator.format_result(posterior, as_percentage=True, decimal_places=2)}")
            print("-" * 70)

        except ValueError as e:
            print(f"\nError: {e}")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")

    def multiple_hypotheses(self):
        """Calculate posteriors for multiple hypotheses."""
        print("\n" + "=" * 70)
        print("MULTIPLE HYPOTHESES")
        print("=" * 70)
        print("\nCalculate posterior probabilities for multiple mutually exclusive")
        print("hypotheses given some evidence.")

        try:
            num_hypotheses = self.get_integer("\nHow many hypotheses? ", min_val=2, max_val=20)

            priors = []
            likelihoods = []

            print("\nEnter prior probabilities (must sum to 1.0):")
            for i in range(num_hypotheses):
                prior = self.get_probability(f"  Hypothesis {i+1} - P(H{i+1}): ")
                priors.append(prior)

            prior_sum = sum(priors)
            if abs(prior_sum - 1.0) > 0.001:
                print(f"\nWarning: Priors sum to {prior_sum}, normalizing to 1.0...")
                priors = [p / prior_sum for p in priors]

            print("\nEnter likelihoods of evidence for each hypothesis:")
            for i in range(num_hypotheses):
                likelihood = self.get_probability(f"  Hypothesis {i+1} - P(E|H{i+1}): ")
                likelihoods.append(likelihood)

            posteriors = self.calculator.bayes_multiple_hypotheses(priors, likelihoods)

            print("\n" + "-" * 70)
            print("RESULTS - POSTERIOR PROBABILITIES")
            print("-" * 70)
            for i, (prior, posterior) in enumerate(zip(priors, posteriors)):
                print(f"Hypothesis {i+1}:")
                print(f"  Prior: {self.calculator.format_result(prior, as_percentage=True, decimal_places=2)}")
                print(f"  Posterior: {self.calculator.format_result(posterior, as_percentage=True, decimal_places=2)}")
            print("-" * 70)

        except ValueError as e:
            print(f"\nError: {e}")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")

    def sequential_update(self):
        """Perform sequential Bayesian updates."""
        print("\n" + "=" * 70)
        print("SEQUENTIAL BAYESIAN UPDATE")
        print("=" * 70)
        print("\nUpdate your beliefs sequentially as new evidence arrives.")
        print("Each posterior becomes the prior for the next piece of evidence.")

        try:
            initial_prior = self.get_probability("\nEnter initial prior probability: ")
            num_updates = self.get_integer("How many pieces of evidence? ", min_val=1, max_val=10)

            likelihoods = []
            likelihood_complements = []

            for i in range(num_updates):
                print(f"\nEvidence {i+1}:")
                likelihood = self.get_probability("  P(E|H) - Likelihood given hypothesis: ")
                likelihood_comp = self.get_probability("  P(E|~H) - Likelihood given NOT hypothesis: ")
                likelihoods.append(likelihood)
                likelihood_complements.append(likelihood_comp)

            posteriors = self.calculator.sequential_update(
                initial_prior, likelihoods, likelihood_complements
            )

            print("\n" + "-" * 70)
            print("RESULTS - SEQUENTIAL UPDATES")
            print("-" * 70)
            print(f"Initial prior: {self.calculator.format_result(initial_prior, as_percentage=True, decimal_places=2)}")
            for i, posterior in enumerate(posteriors):
                print(f"After evidence {i+1}: {self.calculator.format_result(posterior, as_percentage=True, decimal_places=2)}")
            print("-" * 70)

        except ValueError as e:
            print(f"\nError: {e}")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")

    def probability_odds_conversion(self):
        """Convert between probability and odds."""
        print("\n" + "=" * 70)
        print("PROBABILITY/ODDS CONVERSION")
        print("=" * 70)
        print("\n1. Convert Probability to Odds")
        print("2. Convert Odds to Probability")

        choice = self.get_input("\nChoose conversion (1 or 2): ")

        try:
            if choice == "1":
                prob = self.get_probability("\nEnter probability: ")
                odds = self.calculator.probability_to_odds(prob)
                print(f"\nProbability {self.calculator.format_result(prob, as_percentage=True, decimal_places=2)} = Odds of {odds:.4f}:1")

            elif choice == "2":
                odds_input = self.get_input("\nEnter odds (e.g., '3' for 3:1): ")
                odds = float(odds_input)
                prob = self.calculator.odds_to_probability(odds)
                print(f"\nOdds {odds}:1 = Probability {self.calculator.format_result(prob, as_percentage=True, decimal_places=2)}")

            else:
                print("\nInvalid choice.")

        except ValueError as e:
            print(f"\nError: {e}")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")

    def bayes_factor_calculation(self):
        """Calculate Bayes factor."""
        print("\n" + "=" * 70)
        print("BAYES FACTOR")
        print("=" * 70)
        print("\nThe Bayes factor compares the likelihood of evidence under two hypotheses.")
        print("BF > 1 favors H1, BF < 1 favors H2, BF = 1 means equal support")

        try:
            likelihood_h1 = self.get_probability("\nEnter P(E|H1) - Likelihood under hypothesis 1: ")
            likelihood_h2 = self.get_probability("Enter P(E|H2) - Likelihood under hypothesis 2: ")

            bf = self.calculator.bayes_factor(likelihood_h1, likelihood_h2)

            print("\n" + "-" * 70)
            print("RESULT")
            print("-" * 70)
            print(f"Bayes Factor (BF) = {bf:.4f}")

            if bf > 100:
                interpretation = "Decisive evidence for H1"
            elif bf > 30:
                interpretation = "Very strong evidence for H1"
            elif bf > 10:
                interpretation = "Strong evidence for H1"
            elif bf > 3:
                interpretation = "Substantial evidence for H1"
            elif bf > 1:
                interpretation = "Weak evidence for H1"
            elif bf == 1:
                interpretation = "No evidence either way"
            elif bf > 1/3:
                interpretation = "Weak evidence for H2"
            elif bf > 1/10:
                interpretation = "Substantial evidence for H2"
            elif bf > 1/30:
                interpretation = "Strong evidence for H2"
            elif bf > 1/100:
                interpretation = "Very strong evidence for H2"
            else:
                interpretation = "Decisive evidence for H2"

            print(f"Interpretation: {interpretation}")
            print("-" * 70)

        except ValueError as e:
            print(f"\nError: {e}")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled.")

    def show_examples(self):
        """Show example problems and solutions."""
        print("\n" + "=" * 70)
        print("EXAMPLE PROBLEMS")
        print("=" * 70)

        print("\nEXAMPLE 1: Medical Test")
        print("-" * 70)
        print("A disease affects 1% of the population (prior).")
        print("A test is 90% accurate for positive cases (likelihood).")
        print("The test has a 5% false positive rate (likelihood complement).")
        print("\nQuestion: If you test positive, what's the probability you have")
        print("the disease?")
        print("\nSolution:")
        print("  Prior P(Disease) = 0.01")
        print("  Likelihood P(+|Disease) = 0.90")
        print("  Likelihood complement P(+|Healthy) = 0.05")

        result = self.calculator.bayes_theorem_with_complement(0.01, 0.90, 0.05)
        print(f"\n  Answer: {self.calculator.format_result(result, as_percentage=True, decimal_places=2)}")

        print("\n\nEXAMPLE 2: The Monty Hall Problem")
        print("-" * 70)
        print("You choose door 1. Monty opens door 3 (showing a goat).")
        print("Should you switch to door 2?")
        print("\nSolution using Bayes' theorem:")
        print("  P(Car behind door 1) initially = 1/3")
        print("  P(Car behind door 2) initially = 1/3")
        print("\n  After Monty opens door 3:")
        # Normalized priors: we're only considering doors 1 and 2 after door 3 is eliminated
        # Both had equal 1/3 probability, so normalized they're 0.5 each
        priors = [0.5, 0.5]
        likelihoods = [0.5, 1.0]  # Monty's choice probabilities
        posteriors = self.calculator.bayes_multiple_hypotheses(priors, likelihoods)

        print(f"  P(Car behind door 1) = {self.calculator.format_result(posteriors[0], as_percentage=True, decimal_places=2)}")
        print(f"  P(Car behind door 2) = {self.calculator.format_result(posteriors[1], as_percentage=True, decimal_places=2)}")
        print("\n  Conclusion: Yes, you should switch!")

        input("\nPress Enter to continue...")

    def get_probability(self, prompt: str) -> float:
        """
        Get a probability value from user input.

        Accepts decimals (0.5) or percentages (50%).

        Args:
            prompt (str): Prompt to display to user

        Returns:
            float: Probability value between 0 and 1
        """
        while True:
            value = self.get_input(prompt).strip()

            if value.endswith("%"):
                try:
                    prob = float(value[:-1]) / 100
                    if 0 <= prob <= 1:
                        return prob
                except ValueError:
                    pass
            else:
                try:
                    prob = float(value)
                    if 0 <= prob <= 1:
                        return prob
                except ValueError:
                    pass

            print("Invalid input. Enter a value between 0 and 1, or 0% and 100%.")

    def get_integer(self, prompt: str, min_val: int = 1, max_val: int = 100) -> int:
        """
        Get an integer value from user input.

        Args:
            prompt (str): Prompt to display
            min_val (int): Minimum acceptable value
            max_val (int): Maximum acceptable value

        Returns:
            int: Integer value
        """
        while True:
            try:
                value = int(self.get_input(prompt))
                if min_val <= value <= max_val:
                    return value
                print(f"Please enter a value between {min_val} and {max_val}.")
            except ValueError:
                print("Please enter a valid integer.")

    def get_input(self, prompt: str) -> str:
        """
        Get input from user with error handling.

        Args:
            prompt (str): Prompt to display

        Returns:
            str: User input
        """
        try:
            return input(prompt)
        except EOFError:
            print("\n\nExiting...")
            sys.exit(0)


def main():
    """Main entry point for the CLI."""
    try:
        cli = BayesianCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\nExiting... Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
