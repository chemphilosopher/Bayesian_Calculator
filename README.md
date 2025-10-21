# Bayesian Calculator

A comprehensive Python-based calculator for Bayesian probability calculations implementing Bayes' theorem and related statistical computations.

## Features

- **Bayes' Theorem Calculator**: Calculate posterior probabilities using Bayes' theorem
- **Multiple Event Support**: Handle calculations with multiple hypotheses
- **Interactive CLI**: User-friendly command-line interface
- **Flexible Input**: Support for probabilities as decimals or percentages

## Installation

```bash
git clone <repository-url>
cd Bayesian_Calculator
pip install -r requirements.txt
```

## Usage

### Command Line Interface

Run the interactive calculator:

```bash
python cli.py
```

### As a Python Module

```python
from bayesian_calculator import BayesianCalculator

# Create calculator instance
calc = BayesianCalculator()

# Calculate posterior probability
# P(A|B) = P(B|A) * P(A) / P(B)
posterior = calc.bayes_theorem(
    prior=0.01,        # P(A) - Prior probability
    likelihood=0.90,   # P(B|A) - Likelihood
    marginal=0.05      # P(B) - Marginal probability
)

print(f"Posterior probability: {posterior}")
```

## Bayes' Theorem

The calculator implements Bayes' theorem:

```
P(A|B) = [P(B|A) × P(A)] / P(B)
```

Where:
- **P(A|B)**: Posterior probability - Probability of A given B is true
- **P(B|A)**: Likelihood - Probability of B given A is true
- **P(A)**: Prior probability - Initial probability of A
- **P(B)**: Marginal probability - Total probability of B

## Examples

### Medical Test Example

A disease affects 1% of the population. A test for the disease is 90% accurate (true positive rate) and has a 5% false positive rate.

If a person tests positive, what's the probability they actually have the disease?

```python
from bayesian_calculator import BayesianCalculator

calc = BayesianCalculator()

# P(Disease) = 0.01
prior = 0.01

# P(Positive|Disease) = 0.90
likelihood = 0.90

# P(Positive) = P(Positive|Disease)*P(Disease) + P(Positive|No Disease)*P(No Disease)
# P(Positive) = 0.90*0.01 + 0.05*0.99 = 0.0585
marginal = 0.0585

posterior = calc.bayes_theorem(prior, likelihood, marginal)
print(f"Probability of having disease given positive test: {posterior:.2%}")
# Output: 15.38%
```

### Using the helper method to calculate marginal probability

```python
# The calculator can compute marginal probability for you
posterior = calc.bayes_theorem_with_complement(
    prior=0.01,                    # P(Disease)
    likelihood=0.90,               # P(Positive|Disease)
    likelihood_complement=0.05     # P(Positive|No Disease)
)
```

## License

MIT License
