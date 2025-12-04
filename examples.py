#!/usr/bin/env python3
"""
Example use cases for the Bayesian Calculator

Demonstrates practical applications of Bayesian reasoning across various domains.
"""

from bayesian_calculator import BayesianCalculator

# Try to import colorama for colored output
try:
    from colorama import init, Fore, Style
    init()
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False
    class Fore:
        CYAN = YELLOW = GREEN = RED = WHITE = BLUE = MAGENTA = RESET = ""
    class Style:
        BRIGHT = DIM = RESET_ALL = ""


class Display:
    """Output formatting utilities."""

    WIDTH = 70

    @staticmethod
    def accent(text: str) -> str:
        return f"{Fore.CYAN}{text}{Fore.RESET}" if HAS_COLOR else text

    @staticmethod
    def highlight(text: str) -> str:
        return f"{Fore.YELLOW}{text}{Fore.RESET}" if HAS_COLOR else text

    @staticmethod
    def success(text: str) -> str:
        return f"{Fore.GREEN}{text}{Fore.RESET}" if HAS_COLOR else text

    @staticmethod
    def dim(text: str) -> str:
        return f"{Style.DIM}{text}{Style.RESET_ALL}" if HAS_COLOR else text

    @staticmethod
    def bold(text: str) -> str:
        return f"{Style.BRIGHT}{text}{Style.RESET_ALL}" if HAS_COLOR else text

    @staticmethod
    def header(num: int, title: str) -> None:
        print("\n")
        line = "─" * Display.WIDTH
        print(Display.dim(line))
        print(f"  {Display.accent(str(num) + '.')} {Display.bold(title)}")
        print(Display.dim(line))

    @staticmethod
    def scenario(text: str) -> None:
        print(f"\n  {text}")

    @staticmethod
    def detail(text: str) -> None:
        print(f"  {Display.dim('•')} {text}")

    @staticmethod
    def question(text: str) -> None:
        print(f"\n  {Display.dim('?')} {text}")

    @staticmethod
    def calculation(label: str, value: str) -> None:
        print(f"    {label} = {value}")

    @staticmethod
    def result(label: str, value: str) -> None:
        print(f"\n  {Display.dim('→')} {label}: {Display.highlight(value)}")

    @staticmethod
    def insight(text: str) -> None:
        print(f"\n  {Display.dim(text)}")


def medical_diagnosis_example():
    """Medical test accuracy and diagnosis probability."""
    Display.header(1, "Medical Diagnosis")

    calc = BayesianCalculator(precision=4)

    Display.scenario("A rare disease affects 0.1% of the population.")
    Display.detail("Diagnostic test is 99% sensitive (true positive rate)")
    Display.detail("Test has a 2% false positive rate")

    Display.question("If a patient tests positive, what's the probability they have the disease?")

    prior = 0.001
    sensitivity = 0.99
    false_positive = 0.02

    posterior = calc.bayes_theorem_with_complement(
        prior=prior,
        likelihood=sensitivity,
        likelihood_complement=false_positive
    )

    print(f"\n  {Display.dim('Calculation:')}")
    Display.calculation("Prior P(Disease)", str(prior))
    Display.calculation("P(Positive | Disease)", str(sensitivity))
    Display.calculation("P(Positive | Healthy)", str(false_positive))

    Display.result("P(Disease | Positive)", calc.format_result(posterior, as_percentage=True))

    Display.insight("Even with a positive test, the probability is only ~4.7% due to")
    Display.insight("the disease's rarity. This is why base rates matter.")


def spam_filter_example():
    """Email spam classification using Bayesian filtering."""
    Display.header(2, "Spam Detection")

    calc = BayesianCalculator(precision=4)

    Display.scenario("Analyzing email patterns for spam detection.")
    Display.detail("30% of all emails are spam")
    Display.detail("The word 'FREE' appears in 80% of spam emails")
    Display.detail("The word 'FREE' appears in 5% of legitimate emails")

    Display.question("If an email contains 'FREE', what's the probability it's spam?")

    prior_spam = 0.30
    p_free_spam = 0.80
    p_free_legit = 0.05

    posterior = calc.bayes_theorem_with_complement(
        prior=prior_spam,
        likelihood=p_free_spam,
        likelihood_complement=p_free_legit
    )

    print(f"\n  {Display.dim('Calculation:')}")
    Display.calculation("Prior P(Spam)", calc.format_result(prior_spam, as_percentage=True))
    Display.calculation("P('FREE' | Spam)", calc.format_result(p_free_spam, as_percentage=True))
    Display.calculation("P('FREE' | Legit)", calc.format_result(p_free_legit, as_percentage=True))

    Display.result("P(Spam | 'FREE')", calc.format_result(posterior, as_percentage=True))


def weather_prediction_example():
    """Sequential updating of weather predictions."""
    Display.header(3, "Weather Prediction")

    calc = BayesianCalculator(precision=4)

    Display.scenario("Starting with 40% belief it will rain today.")
    Display.detail("Dark clouds appear (85% on rainy days, 30% on dry days)")
    Display.detail("Temperature drops (70% on rainy days, 20% on dry days)")
    Display.detail("Wind picks up (80% on rainy days, 40% on dry days)")

    Display.question("How does belief update with each observation?")

    initial_prior = 0.40
    likelihoods = [0.85, 0.70, 0.80]
    complements = [0.30, 0.20, 0.40]
    observations = ["Dark clouds", "Temperature drops", "Wind picks up"]

    updates = calc.sequential_update(initial_prior, likelihoods, complements)

    print(f"\n  {Display.dim('Sequential updates:')}")
    print(f"    Initial: {Display.highlight(calc.format_result(initial_prior, as_percentage=True))}")

    for obs, prob in zip(observations, updates):
        print(f"    After {obs}: {Display.highlight(calc.format_result(prob, as_percentage=True))}")

    Display.result("Final probability of rain", calc.format_result(updates[-1], as_percentage=True))


def multiple_suspects_example():
    """Criminal investigation with multiple suspects."""
    Display.header(4, "Criminal Investigation")

    calc = BayesianCalculator(precision=4)

    Display.scenario("Three suspects with equal initial suspicion.")
    Display.detail("Alice: Was seen near the scene (evidence likelihood: 70%)")
    Display.detail("Bob: Had a motive (evidence likelihood: 50%)")
    Display.detail("Carol: Had opportunity (evidence likelihood: 80%)")

    Display.question("After considering evidence, what are the updated probabilities?")

    suspects = ["Alice", "Bob", "Carol"]
    priors = [1/3, 1/3, 1/3]
    likelihoods = [0.70, 0.50, 0.80]

    posteriors = calc.bayes_multiple_hypotheses(priors, likelihoods)

    print(f"\n  {Display.dim('Results:')}")
    for suspect, prior, posterior in zip(suspects, priors, posteriors):
        prior_str = calc.format_result(prior, as_percentage=True)
        post_str = calc.format_result(posterior, as_percentage=True)
        print(f"    {suspect}: {prior_str} {Display.dim('→')} {Display.highlight(post_str)}")

    most_likely = suspects[posteriors.index(max(posteriors))]
    Display.result("Most likely suspect", most_likely)


def clinical_trial_example():
    """Interpreting clinical trial results using Bayes factor."""
    Display.header(5, "Clinical Trial Analysis")

    calc = BayesianCalculator(precision=4)

    Display.scenario("Testing a new drug for headache relief.")
    Display.detail("H1: Drug is effective (70% relief rate observed)")
    Display.detail("H2: Drug is placebo (30% relief rate observed)")

    Display.question("What does the Bayes factor tell us?")

    likelihood_h1 = 0.70
    likelihood_h2 = 0.30

    bf = calc.bayes_factor(likelihood_h1, likelihood_h2)

    print(f"\n  {Display.dim('Calculation:')}")
    Display.calculation("P(Evidence | Drug works)", calc.format_result(likelihood_h1, as_percentage=True))
    Display.calculation("P(Evidence | Placebo)", calc.format_result(likelihood_h2, as_percentage=True))

    Display.result("Bayes Factor", f"{bf:.2f}")

    strength = "substantial to strong" if bf > 3 else "weak to moderate" if bf > 1 else "weak"
    Display.insight(f"A Bayes factor of {bf:.2f} indicates {strength} evidence")
    Display.insight("that the drug is effective compared to placebo.")


def probability_odds_example():
    """Converting between probabilities and odds."""
    Display.header(6, "Probability & Odds Conversions")

    calc = BayesianCalculator(precision=4)

    Display.scenario("Common conversions between probability and odds.")

    probabilities = [0.25, 0.50, 0.75, 0.90, 0.10]

    print(f"\n  {Display.dim('Probability → Odds:')}")
    for prob in probabilities:
        odds = calc.probability_to_odds(prob)
        prob_str = calc.format_result(prob, as_percentage=True)
        print(f"    {prob_str:>8} → {Display.highlight(f'{odds:.2f}:1')}")

    print(f"\n  {Display.dim('Odds → Probability:')}")
    odds_values = [1, 2, 3, 4, 9]
    for odds in odds_values:
        prob = calc.odds_to_probability(odds)
        prob_str = calc.format_result(prob, as_percentage=True)
        print(f"    {odds}:1 → {Display.highlight(prob_str)}")


def monty_hall_example():
    """The famous Monty Hall problem."""
    Display.header(7, "The Monty Hall Problem")

    calc = BayesianCalculator(precision=4)

    Display.scenario("You're on a game show with three doors.")
    Display.detail("Behind one door is a car, behind the others are goats")
    Display.detail("You pick door 1")
    Display.detail("The host opens door 3, revealing a goat")

    Display.question("Should you switch to door 2?")

    priors = [1/3, 1/3]
    likelihoods = [1/2, 1]  # Host's probability of opening door 3

    posteriors = calc.bayes_multiple_hypotheses(priors, likelihoods)

    print(f"\n  {Display.dim('After host opens door 3:')}")
    print(f"    P(Car behind door 1) = {Display.highlight(calc.format_result(posteriors[0], as_percentage=True))}")
    print(f"    P(Car behind door 2) = {Display.highlight(calc.format_result(posteriors[1], as_percentage=True))}")

    print(f"\n  {Display.success('Yes, switch!')} Switching doubles your probability of winning.")

    Display.insight("This counterintuitive result shows the power of Bayesian thinking.")


def drug_testing_example():
    """Drug testing and false positives."""
    Display.header(8, "Workplace Drug Testing")

    calc = BayesianCalculator(precision=4)

    Display.scenario("A company conducts random drug testing.")
    Display.detail("2% of employees actually use drugs")
    Display.detail("Test is 95% sensitive (detects 95% of users)")
    Display.detail("Test has a 3% false positive rate")

    Display.question("If an employee tests positive, what's the probability they use drugs?")

    prior = 0.02
    sensitivity = 0.95
    false_positive = 0.03

    posterior = calc.bayes_theorem_with_complement(
        prior=prior,
        likelihood=sensitivity,
        likelihood_complement=false_positive
    )

    print(f"\n  {Display.dim('Calculation:')}")
    Display.calculation("Prior P(Drug use)", calc.format_result(prior, as_percentage=True))
    Display.calculation("P(Positive | Drug use)", calc.format_result(sensitivity, as_percentage=True))
    Display.calculation("P(Positive | No drugs)", calc.format_result(false_positive, as_percentage=True))

    Display.result("P(Drug use | Positive)", calc.format_result(posterior, as_percentage=True))

    Display.insight(f"Only ~{posterior*100:.0f}% of positive tests indicate actual drug use.")
    Display.insight("This is why confirmatory testing is essential.")


def main():
    """Run all examples."""
    print()
    print(Display.dim("─" * Display.WIDTH))
    print()
    print(f"  {Display.bold('Bayesian Calculator')} {Display.dim('— Examples')}")
    print()
    print(Display.dim("─" * Display.WIDTH))

    examples = [
        medical_diagnosis_example,
        spam_filter_example,
        weather_prediction_example,
        multiple_suspects_example,
        clinical_trial_example,
        probability_odds_example,
        monty_hall_example,
        drug_testing_example,
    ]

    for example in examples:
        example()

    print("\n")
    print(Display.dim("─" * Display.WIDTH))
    print()
    print(f"  {Display.dim('These examples demonstrate Bayesian reasoning across')}")
    print(f"  {Display.dim('medicine, technology, meteorology, forensics, and more.')}")
    print()
    print(Display.dim("─" * Display.WIDTH))
    print()


if __name__ == "__main__":
    main()
