"""
Example use cases for the Bayesian Calculator

This file demonstrates various applications of Bayesian reasoning
using the BayesianCalculator class.
"""

from bayesian_calculator import BayesianCalculator


def medical_diagnosis_example():
    """
    Example: Medical test accuracy and diagnosis probability.

    A classic application of Bayes' theorem in medicine.
    """
    print("=" * 80)
    print("EXAMPLE 1: Medical Diagnosis")
    print("=" * 80)

    calc = BayesianCalculator(precision=4)

    print("\nScenario:")
    print("- A rare disease affects 0.1% of the population")
    print("- A diagnostic test is 99% sensitive (true positive rate)")
    print("- The test has a 2% false positive rate")
    print("\nQuestion: If a patient tests positive, what is the probability")
    print("they actually have the disease?")

    prior = 0.001  # 0.1% have the disease
    sensitivity = 0.99  # P(positive test | disease)
    false_positive_rate = 0.02  # P(positive test | no disease)

    # Calculate posterior probability
    posterior = calc.bayes_theorem_with_complement(
        prior=prior,
        likelihood=sensitivity,
        likelihood_complement=false_positive_rate
    )

    print("\nCalculation:")
    print(f"  Prior P(Disease) = {prior}")
    print(f"  P(Positive | Disease) = {sensitivity}")
    print(f"  P(Positive | Healthy) = {false_positive_rate}")
    print(f"\n  Posterior P(Disease | Positive) = {calc.format_result(posterior, as_percentage=True)}")

    print("\nInterpretation:")
    print(f"  Even with a positive test, there's only a {calc.format_result(posterior, as_percentage=True)}")
    print("  chance of actually having the disease due to its rarity.")
    print("  This demonstrates the importance of considering base rates!")


def spam_filter_example():
    """
    Example: Email spam classification using Bayesian filtering.
    """
    print("\n\n" + "=" * 80)
    print("EXAMPLE 2: Spam Email Detection")
    print("=" * 80)

    calc = BayesianCalculator(precision=4)

    print("\nScenario:")
    print("- 30% of all emails are spam")
    print("- The word 'FREE' appears in 80% of spam emails")
    print("- The word 'FREE' appears in 5% of legitimate emails")
    print("\nQuestion: If an email contains 'FREE', what's the probability it's spam?")

    prior_spam = 0.30
    p_free_given_spam = 0.80
    p_free_given_legit = 0.05

    posterior = calc.bayes_theorem_with_complement(
        prior=prior_spam,
        likelihood=p_free_given_spam,
        likelihood_complement=p_free_given_legit
    )

    print("\nCalculation:")
    print(f"  Prior P(Spam) = {calc.format_result(prior_spam, as_percentage=True)}")
    print(f"  P('FREE' | Spam) = {calc.format_result(p_free_given_spam, as_percentage=True)}")
    print(f"  P('FREE' | Legit) = {calc.format_result(p_free_given_legit, as_percentage=True)}")
    print(f"\n  Posterior P(Spam | 'FREE') = {calc.format_result(posterior, as_percentage=True)}")


def weather_prediction_example():
    """
    Example: Sequential updating of weather predictions.
    """
    print("\n\n" + "=" * 80)
    print("EXAMPLE 3: Weather Prediction with Sequential Updates")
    print("=" * 80)

    calc = BayesianCalculator(precision=4)

    print("\nScenario:")
    print("You start with a 40% belief it will rain today.")
    print("Throughout the day, you observe:")
    print("  1. Dark clouds appear (happens in 85% of rainy days, 30% of dry days)")
    print("  2. Temperature drops (happens in 70% of rainy days, 20% of dry days)")
    print("  3. Wind picks up (happens in 80% of rainy days, 40% of dry days)")
    print("\nHow does your belief update with each observation?")

    initial_prior = 0.40
    likelihoods = [0.85, 0.70, 0.80]
    likelihood_complements = [0.30, 0.20, 0.40]

    observations = ["Dark clouds", "Temperature drops", "Wind picks up"]

    updates = calc.sequential_update(initial_prior, likelihoods, likelihood_complements)

    print("\nSequential Updates:")
    print(f"  Initial belief: {calc.format_result(initial_prior, as_percentage=True)}")

    for i, (obs, prob) in enumerate(zip(observations, updates)):
        print(f"  After '{obs}': {calc.format_result(prob, as_percentage=True)}")

    print(f"\nFinal probability of rain: {calc.format_result(updates[-1], as_percentage=True)}")


def multiple_suspects_example():
    """
    Example: Criminal investigation with multiple suspects.
    """
    print("\n\n" + "=" * 80)
    print("EXAMPLE 4: Criminal Investigation - Multiple Suspects")
    print("=" * 80)

    calc = BayesianCalculator(precision=4)

    print("\nScenario:")
    print("A crime was committed. Three suspects with equal initial suspicion:")
    print("  - Alice: Was seen near the scene (evidence likelihood: 70%)")
    print("  - Bob: Had a motive (evidence likelihood: 50%)")
    print("  - Carol: Had opportunity (evidence likelihood: 80%)")
    print("\nQuestion: After considering the evidence, what are the updated")
    print("probabilities for each suspect?")

    suspects = ["Alice", "Bob", "Carol"]
    priors = [1/3, 1/3, 1/3]  # Equal initial suspicion
    likelihoods = [0.70, 0.50, 0.80]  # Evidence likelihood for each

    posteriors = calc.bayes_multiple_hypotheses(priors, likelihoods)

    print("\nResults:")
    for suspect, prior, posterior in zip(suspects, priors, posteriors):
        print(f"  {suspect}:")
        print(f"    Prior: {calc.format_result(prior, as_percentage=True)}")
        print(f"    Posterior: {calc.format_result(posterior, as_percentage=True)}")

    most_likely = suspects[posteriors.index(max(posteriors))]
    print(f"\nMost likely suspect: {most_likely}")


def clinical_trial_example():
    """
    Example: Interpreting clinical trial results using Bayes factor.
    """
    print("\n\n" + "=" * 80)
    print("EXAMPLE 5: Clinical Trial Analysis - Bayes Factor")
    print("=" * 80)

    calc = BayesianCalculator(precision=4)

    print("\nScenario:")
    print("Testing a new drug for headache relief:")
    print("  - H1: Drug is effective (70% relief rate observed)")
    print("  - H2: Drug is placebo (30% relief rate observed)")
    print("\nQuestion: What does the Bayes factor tell us about the evidence?")

    likelihood_h1 = 0.70  # Relief rate if drug works
    likelihood_h2 = 0.30  # Relief rate if placebo

    bf = calc.bayes_factor(likelihood_h1, likelihood_h2)

    print("\nCalculation:")
    print(f"  P(Evidence | H1: Drug works) = {calc.format_result(likelihood_h1, as_percentage=True)}")
    print(f"  P(Evidence | H2: Placebo) = {calc.format_result(likelihood_h2, as_percentage=True)}")
    print(f"\n  Bayes Factor = {bf:.4f}")

    print("\nInterpretation:")
    if bf > 3:
        strength = "substantial to strong"
    elif bf > 1:
        strength = "weak to moderate"
    else:
        strength = "weak"

    print(f"  The Bayes factor of {bf:.2f} indicates {strength} evidence")
    print(f"  that the drug is effective compared to placebo.")


def probability_odds_example():
    """
    Example: Converting between probabilities and odds.
    """
    print("\n\n" + "=" * 80)
    print("EXAMPLE 6: Probability and Odds Conversions")
    print("=" * 80)

    calc = BayesianCalculator(precision=4)

    print("\nCommon conversions between probability and odds:")

    probabilities = [0.25, 0.50, 0.75, 0.90, 0.10]

    print("\nProbability → Odds:")
    for prob in probabilities:
        odds = calc.probability_to_odds(prob)
        print(f"  {calc.format_result(prob, as_percentage=True)} → {odds:.2f}:1")

    print("\nOdds → Probability:")
    odds_values = [1, 2, 3, 4, 9]
    for odds in odds_values:
        prob = calc.odds_to_probability(odds)
        print(f"  {odds}:1 → {calc.format_result(prob, as_percentage=True)}")


def monty_hall_example():
    """
    Example: The famous Monty Hall problem.
    """
    print("\n\n" + "=" * 80)
    print("EXAMPLE 7: The Monty Hall Problem")
    print("=" * 80)

    calc = BayesianCalculator(precision=4)

    print("\nScenario:")
    print("You're on a game show with three doors. Behind one is a car,")
    print("behind the others are goats. You pick door 1. The host (who knows")
    print("what's behind each door) opens door 3, revealing a goat.")
    print("\nQuestion: Should you switch to door 2?")

    print("\nBayesian Analysis:")
    print("After host opens door 3:")

    # Two hypotheses: car is behind door 1 or door 2
    # Normalized priors: we're only considering doors 1 and 2 after door 3 is eliminated
    # Both had equal 1/3 probability, so normalized they're 0.5 each
    priors = [0.5, 0.5]

    # Likelihood that host opens door 3 given car location:
    # If car behind door 1: host randomly picks door 2 or 3 → 1/2
    # If car behind door 2: host must pick door 3 → 1
    likelihoods = [0.5, 1.0]

    posteriors = calc.bayes_multiple_hypotheses(priors, likelihoods)

    print(f"  P(Car behind door 1 | Host opens 3) = {calc.format_result(posteriors[0], as_percentage=True)}")
    print(f"  P(Car behind door 2 | Host opens 3) = {calc.format_result(posteriors[1], as_percentage=True)}")

    print("\nConclusion:")
    print("  Yes! Switching to door 2 doubles your probability of winning!")
    print("  This counterintuitive result demonstrates the power of Bayesian thinking.")


def drug_testing_example():
    """
    Example: Drug testing and false positives.
    """
    print("\n\n" + "=" * 80)
    print("EXAMPLE 8: Workplace Drug Testing")
    print("=" * 80)

    calc = BayesianCalculator(precision=4)

    print("\nScenario:")
    print("A company conducts random drug testing:")
    print("  - 2% of employees actually use drugs")
    print("  - The test is 95% sensitive (detects 95% of users)")
    print("  - The test has a 3% false positive rate")
    print("\nQuestion: If an employee tests positive, what's the probability")
    print("they actually use drugs?")

    prior = 0.02  # 2% use drugs
    sensitivity = 0.95  # True positive rate
    false_positive = 0.03  # False positive rate

    posterior = calc.bayes_theorem_with_complement(
        prior=prior,
        likelihood=sensitivity,
        likelihood_complement=false_positive
    )

    print("\nCalculation:")
    print(f"  Prior P(Drug use) = {calc.format_result(prior, as_percentage=True)}")
    print(f"  P(Positive | Drug use) = {calc.format_result(sensitivity, as_percentage=True)}")
    print(f"  P(Positive | No drug use) = {calc.format_result(false_positive, as_percentage=True)}")
    print(f"\n  Posterior P(Drug use | Positive) = {calc.format_result(posterior, as_percentage=True)}")

    print("\nInterpretation:")
    print(f"  Only {calc.format_result(posterior, as_percentage=True)} of positive tests")
    print("  indicate actual drug use. This demonstrates why confirmatory")
    print("  testing is important when base rates are low!")


def main():
    """Run all examples."""
    examples = [
        medical_diagnosis_example,
        spam_filter_example,
        weather_prediction_example,
        multiple_suspects_example,
        clinical_trial_example,
        probability_odds_example,
        monty_hall_example,
        drug_testing_example
    ]

    for example in examples:
        example()

    print("\n\n" + "=" * 80)
    print("End of Examples")
    print("=" * 80)
    print("\nThese examples demonstrate the versatility of Bayesian reasoning")
    print("across various domains: medicine, technology, meteorology, forensics,")
    print("and more. Bayes' theorem provides a rigorous framework for updating")
    print("beliefs in light of new evidence.")


if __name__ == "__main__":
    main()
