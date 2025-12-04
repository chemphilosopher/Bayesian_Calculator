# Bayesian Calculator

A Python calculator for Bayesian probability calculations. Clean terminal interface with optional color support.

## Features

- **Bayes' Theorem** — Calculate posterior probabilities
- **Multiple Hypotheses** — Handle mutually exclusive hypotheses
- **Sequential Updates** — Chain evidence for evolving beliefs
- **Bayes Factor** — Compare hypothesis strength
- **Probability/Odds Conversion** — Convert between formats

## Quick Start

```bash
# Run interactive CLI
python cli.py

# Run examples
python examples.py

# Run tests
python -m unittest test_bayesian_calculator
```

## Installation

```bash
git clone <repository-url>
cd Bayesian_Calculator

# Optional: Install colorama for colored output
pip install colorama
```

## Usage

### Interactive CLI

```bash
python cli.py
```

The CLI provides a menu-driven interface for all calculations.

### As a Module

```python
from bayesian_calculator import BayesianCalculator

calc = BayesianCalculator()

# Basic Bayes' theorem
posterior = calc.bayes_theorem(
    prior=0.01,
    likelihood=0.90,
    marginal=0.0585
)

# With automatic marginal calculation
posterior = calc.bayes_theorem_with_complement(
    prior=0.01,
    likelihood=0.90,
    likelihood_complement=0.05
)

print(calc.format_result(posterior, as_percentage=True))
# Output: 15.38%
```

## Example: Medical Testing

A disease affects 1% of the population. A test is 90% accurate with a 5% false positive rate. If you test positive, what's the probability you have it?

```python
from bayesian_calculator import BayesianCalculator

calc = BayesianCalculator()
result = calc.bayes_theorem_with_complement(
    prior=0.01,
    likelihood=0.90,
    likelihood_complement=0.05
)

print(f"Probability: {calc.format_result(result, as_percentage=True)}")
# Output: 15.38%
```

Only ~15% — base rates matter.

## API Reference

### BayesianCalculator

| Method | Description |
|--------|-------------|
| `bayes_theorem(prior, likelihood, marginal)` | Basic Bayes' theorem |
| `bayes_theorem_with_complement(prior, likelihood, likelihood_complement)` | Auto-calculates marginal |
| `marginal_probability(prior, likelihood, likelihood_complement)` | Law of total probability |
| `bayes_multiple_hypotheses(priors, likelihoods)` | Multiple hypothesis posteriors |
| `sequential_update(initial_prior, likelihoods, complements)` | Chain evidence updates |
| `bayes_factor(likelihood_h1, likelihood_h2)` | Compare hypotheses |
| `probability_to_odds(probability)` | Convert to odds |
| `odds_to_probability(odds)` | Convert to probability |
| `format_result(probability, as_percentage, decimal_places)` | Format output |

## Requirements

- Python 3.7+
- No external dependencies for core functionality
- Optional: `colorama` for colored terminal output

## License

MIT
