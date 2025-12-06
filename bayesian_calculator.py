"""
Bayesian Calculator Module

This module provides tools for calculating Bayesian probabilities using Bayes' theorem
and related statistical computations.
"""

from typing import List, Dict, Union, Optional


class BayesianCalculator:
    """
    A calculator for Bayesian probability calculations.

    This class implements various methods for calculating probabilities using
    Bayes' theorem and related formulas.
    """

    def __init__(self, precision: int = 6):
        """
        Initialize the Bayesian Calculator.

        Args:
            precision (int): Number of decimal places for results (default: 6)

        Raises:
            ValueError: If precision is not a non-negative integer
        """
        if not isinstance(precision, int):
            raise ValueError(f"Precision must be an integer, got {type(precision).__name__}")
        if precision < 0:
            raise ValueError(f"Precision must be non-negative, got {precision}")
        self.precision = precision

    def bayes_theorem(self, prior: float, likelihood: float, marginal: float) -> float:
        """
        Calculate posterior probability using Bayes' theorem.

        Formula: P(A|B) = P(B|A) * P(A) / P(B)

        Args:
            prior (float): P(A) - Prior probability of hypothesis A
            likelihood (float): P(B|A) - Likelihood of evidence B given A
            marginal (float): P(B) - Marginal probability of evidence B

        Returns:
            float: P(A|B) - Posterior probability of A given B

        Raises:
            ValueError: If any probability is not in range [0, 1] or marginal is 0

        Example:
            >>> calc = BayesianCalculator()
            >>> calc.bayes_theorem(0.01, 0.90, 0.0585)
            0.153846
        """
        self._validate_probability(prior, "Prior")
        self._validate_probability(likelihood, "Likelihood")
        self._validate_probability(marginal, "Marginal")

        if marginal == 0:
            raise ValueError("Marginal probability cannot be zero")

        posterior = (likelihood * prior) / marginal
        return round(posterior, self.precision)

    def bayes_theorem_with_complement(
        self,
        prior: float,
        likelihood: float,
        likelihood_complement: float
    ) -> float:
        """
        Calculate posterior probability with automatic marginal calculation.

        This method automatically calculates the marginal probability using
        the law of total probability.

        Formula: P(A|B) = P(B|A) * P(A) / [P(B|A)*P(A) + P(B|~A)*P(~A)]

        Args:
            prior (float): P(A) - Prior probability of hypothesis A
            likelihood (float): P(B|A) - Likelihood of B given A
            likelihood_complement (float): P(B|~A) - Likelihood of B given not A

        Returns:
            float: P(A|B) - Posterior probability of A given B

        Example:
            >>> calc = BayesianCalculator()
            >>> calc.bayes_theorem_with_complement(0.01, 0.90, 0.05)
            0.153846
        """
        self._validate_probability(prior, "Prior")
        self._validate_probability(likelihood, "Likelihood")
        self._validate_probability(likelihood_complement, "Likelihood complement")

        # Calculate marginal probability using law of total probability
        marginal = self.marginal_probability(prior, likelihood, likelihood_complement)

        return self.bayes_theorem(prior, likelihood, marginal)

    def marginal_probability(
        self,
        prior: float,
        likelihood: float,
        likelihood_complement: float
    ) -> float:
        """
        Calculate marginal probability using law of total probability.

        Formula: P(B) = P(B|A)*P(A) + P(B|~A)*P(~A)

        Args:
            prior (float): P(A) - Prior probability
            likelihood (float): P(B|A) - Likelihood given A
            likelihood_complement (float): P(B|~A) - Likelihood given not A

        Returns:
            float: P(B) - Marginal probability
        """
        self._validate_probability(prior, "Prior")
        self._validate_probability(likelihood, "Likelihood")
        self._validate_probability(likelihood_complement, "Likelihood complement")

        prior_complement = 1 - prior
        marginal = (likelihood * prior) + (likelihood_complement * prior_complement)

        return round(marginal, self.precision)

    def bayes_multiple_hypotheses(
        self,
        priors: List[float],
        likelihoods: List[float]
    ) -> List[float]:
        """
        Calculate posterior probabilities for multiple mutually exclusive hypotheses.

        Args:
            priors (List[float]): Prior probabilities for each hypothesis
            likelihoods (List[float]): Likelihoods of evidence for each hypothesis

        Returns:
            List[float]: Posterior probabilities for each hypothesis

        Raises:
            ValueError: If priors don't sum to 1 or lists have different lengths

        Example:
            >>> calc = BayesianCalculator()
            >>> priors = [0.25, 0.25, 0.50]
            >>> likelihoods = [0.8, 0.5, 0.3]
            >>> calc.bayes_multiple_hypotheses(priors, likelihoods)
            [0.421053, 0.263158, 0.315789]
        """
        if len(priors) != len(likelihoods):
            raise ValueError("Priors and likelihoods must have the same length")

        # Validate priors and likelihoods in a single pass
        for i, (prior, likelihood) in enumerate(zip(priors, likelihoods)):
            self._validate_probability(prior, f"Prior {i}")
            self._validate_probability(likelihood, f"Likelihood {i}")

        if not self._is_close(sum(priors), 1.0):
            raise ValueError(f"Priors must sum to 1.0, got {sum(priors)}")

        # Calculate marginal probability (total probability of evidence)
        marginal = sum(p * l for p, l in zip(priors, likelihoods))

        if marginal == 0:
            raise ValueError("Marginal probability is zero - cannot calculate posteriors")

        # Calculate posterior for each hypothesis
        posteriors = [(l * p) / marginal for p, l in zip(priors, likelihoods)]

        # Round posteriors and ensure they sum to exactly 1.0 to avoid floating-point errors
        rounded = [round(p, self.precision) for p in posteriors]
        # Adjust the last value to ensure sum equals 1.0
        total = sum(rounded[:-1])
        rounded[-1] = round(1.0 - total, self.precision)

        return rounded

    def odds_to_probability(self, odds: float) -> float:
        """
        Convert odds to probability.

        Formula: P = odds / (1 + odds)

        Args:
            odds (float): Odds value (must be non-negative)

        Returns:
            float: Probability

        Example:
            >>> calc = BayesianCalculator()
            >>> calc.odds_to_probability(3)  # 3:1 odds
            0.75
        """
        if odds < 0:
            raise ValueError("Odds must be non-negative")

        probability = odds / (1 + odds)
        return round(probability, self.precision)

    def probability_to_odds(self, probability: float) -> float:
        """
        Convert probability to odds.

        Formula: odds = P / (1 - P)

        Args:
            probability (float): Probability value [0, 1]

        Returns:
            float: Odds

        Example:
            >>> calc = BayesianCalculator()
            >>> calc.probability_to_odds(0.75)
            3.0
        """
        self._validate_probability(probability, "Probability")

        if probability == 1:
            raise ValueError("Cannot convert probability of 1 to odds (would be infinite)")

        odds = probability / (1 - probability)
        return round(odds, self.precision)

    def bayes_factor(self, likelihood_h1: float, likelihood_h2: float) -> float:
        """
        Calculate Bayes factor comparing two hypotheses.

        The Bayes factor is the ratio of likelihoods and indicates the strength
        of evidence for one hypothesis over another.

        Args:
            likelihood_h1 (float): P(E|H1) - Likelihood under hypothesis 1
            likelihood_h2 (float): P(E|H2) - Likelihood under hypothesis 2

        Returns:
            float: Bayes factor (BF > 1 favors H1, BF < 1 favors H2)

        Example:
            >>> calc = BayesianCalculator()
            >>> calc.bayes_factor(0.9, 0.3)
            3.0
        """
        self._validate_probability(likelihood_h1, "Likelihood H1")
        self._validate_probability(likelihood_h2, "Likelihood H2")

        if likelihood_h2 == 0:
            raise ValueError("Likelihood for hypothesis 2 cannot be zero")

        bayes_factor = likelihood_h1 / likelihood_h2
        return round(bayes_factor, self.precision)

    def sequential_update(
        self,
        initial_prior: float,
        likelihoods: List[float],
        likelihood_complements: List[float]
    ) -> List[float]:
        """
        Perform sequential Bayesian updates with multiple pieces of evidence.

        Each posterior becomes the prior for the next update.

        Args:
            initial_prior (float): Initial prior probability
            likelihoods (List[float]): Likelihoods for each piece of evidence
            likelihood_complements (List[float]): Complement likelihoods for each evidence

        Returns:
            List[float]: List of posteriors after each update

        Example:
            >>> calc = BayesianCalculator()
            >>> calc.sequential_update(0.5, [0.8, 0.9], [0.2, 0.3])
            [0.8, 0.923077]
        """
        if len(likelihoods) != len(likelihood_complements):
            raise ValueError("Likelihoods and complements must have same length")

        posteriors = []
        current_prior = initial_prior

        for likelihood, likelihood_comp in zip(likelihoods, likelihood_complements):
            posterior = self.bayes_theorem_with_complement(
                current_prior, likelihood, likelihood_comp
            )
            posteriors.append(posterior)
            current_prior = posterior

        return posteriors

    def _validate_probability(self, value: float, name: str) -> None:
        """
        Validate that a value is a valid probability [0, 1].

        Args:
            value (float): Value to validate
            name (str): Name of the parameter for error messages

        Raises:
            ValueError: If value is not in [0, 1]
        """
        if not isinstance(value, (int, float)):
            raise ValueError(f"{name} must be a number, got {type(value).__name__}")

        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be between 0 and 1, got {value}")

    def _is_close(self, a: float, b: float, tolerance: float = 1e-9) -> bool:
        """
        Check if two floats are approximately equal.

        Args:
            a (float): First value
            b (float): Second value
            tolerance (float): Acceptable difference

        Returns:
            bool: True if values are within tolerance
        """
        return abs(a - b) < tolerance

    def format_result(
        self,
        probability: float,
        as_percentage: bool = False,
        decimal_places: Optional[int] = None
    ) -> str:
        """
        Format probability result for display.

        Args:
            probability (float): Probability to format
            as_percentage (bool): If True, format as percentage
            decimal_places (int): Number of decimal places (uses self.precision if None)

        Returns:
            str: Formatted probability string
        """
        places = decimal_places if decimal_places is not None else self.precision

        if as_percentage:
            return f"{probability * 100:.{places}f}%"
        else:
            return f"{probability:.{places}f}"


def main():
    """
    Demonstration of the Bayesian Calculator.
    """
    calc = BayesianCalculator(precision=4)

    print("=" * 60)
    print("Bayesian Calculator - Demonstration")
    print("=" * 60)

    # Example 1: Medical test
    print("\n1. Medical Test Example")
    print("-" * 60)
    print("A disease affects 1% of the population.")
    print("Test accuracy: 90% (true positive rate)")
    print("False positive rate: 5%")
    print("\nQuestion: If someone tests positive, what's the probability")
    print("they actually have the disease?")

    posterior = calc.bayes_theorem_with_complement(
        prior=0.01,
        likelihood=0.90,
        likelihood_complement=0.05
    )

    print(f"\nAnswer: {calc.format_result(posterior, as_percentage=True, decimal_places=2)}")

    # Example 2: Multiple hypotheses
    print("\n\n2. Multiple Hypotheses Example")
    print("-" * 60)
    print("Three boxes: Red (25%), Green (25%), Blue (50%)")
    print("Likelihood of drawing a gold coin from each:")
    print("  Red: 80%, Green: 50%, Blue: 30%")
    print("\nQuestion: If you draw a gold coin, what's the probability")
    print("it came from each box?")

    priors = [0.25, 0.25, 0.50]
    likelihoods = [0.8, 0.5, 0.3]
    posteriors = calc.bayes_multiple_hypotheses(priors, likelihoods)

    print("\nPosterior probabilities:")
    for box, prob in zip(["Red", "Green", "Blue"], posteriors):
        print(f"  {box}: {calc.format_result(prob, as_percentage=True, decimal_places=2)}")

    # Example 3: Sequential updating
    print("\n\n3. Sequential Bayesian Update Example")
    print("-" * 60)
    print("Initial belief: 50% chance of rain")
    print("Evidence 1: Dark clouds (80% if rain, 20% if no rain)")
    print("Evidence 2: Wind picks up (90% if rain, 30% if no rain)")

    updates = calc.sequential_update(
        initial_prior=0.5,
        likelihoods=[0.8, 0.9],
        likelihood_complements=[0.2, 0.3]
    )

    print(f"\nAfter seeing dark clouds: {calc.format_result(updates[0], as_percentage=True, decimal_places=2)}")
    print(f"After wind picks up: {calc.format_result(updates[1], as_percentage=True, decimal_places=2)}")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
