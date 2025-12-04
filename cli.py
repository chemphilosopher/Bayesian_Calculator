#!/usr/bin/env python3
"""
Interactive CLI for Bayesian Calculator

A professional command-line interface for performing Bayesian probability calculations.
"""

import sys
from typing import Optional, List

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

from bayesian_calculator import BayesianCalculator


class Theme:
    """UI theme configuration."""

    # Box drawing characters
    TOP_LEFT = "╭"
    TOP_RIGHT = "╮"
    BOTTOM_LEFT = "╰"
    BOTTOM_RIGHT = "╯"
    HORIZONTAL = "─"
    VERTICAL = "│"
    TEE_RIGHT = "├"
    TEE_LEFT = "┤"

    # Widths
    WIDTH = 60
    INNER_WIDTH = WIDTH - 4

    # Colors (graceful fallback if colorama not installed)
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
    def error(text: str) -> str:
        return f"{Fore.RED}{text}{Fore.RESET}" if HAS_COLOR else text

    @staticmethod
    def dim(text: str) -> str:
        return f"{Style.DIM}{text}{Style.RESET_ALL}" if HAS_COLOR else text

    @staticmethod
    def bold(text: str) -> str:
        return f"{Style.BRIGHT}{text}{Style.RESET_ALL}" if HAS_COLOR else text


class UI:
    """UI rendering utilities."""

    @staticmethod
    def box_top() -> str:
        return f"{Theme.TOP_LEFT}{Theme.HORIZONTAL * (Theme.WIDTH - 2)}{Theme.TOP_RIGHT}"

    @staticmethod
    def box_bottom() -> str:
        return f"{Theme.BOTTOM_LEFT}{Theme.HORIZONTAL * (Theme.WIDTH - 2)}{Theme.BOTTOM_RIGHT}"

    @staticmethod
    def box_divider() -> str:
        return f"{Theme.TEE_RIGHT}{Theme.HORIZONTAL * (Theme.WIDTH - 2)}{Theme.TEE_LEFT}"

    @staticmethod
    def box_line(text: str = "", align: str = "left") -> str:
        # Calculate visible length (strip ANSI codes for padding)
        import re
        visible_text = re.sub(r'\x1b\[[0-9;]*m', '', text)
        padding = Theme.INNER_WIDTH - len(visible_text)

        if align == "center":
            left_pad = padding // 2
            right_pad = padding - left_pad
            content = " " * left_pad + text + " " * right_pad
        elif align == "right":
            content = " " * padding + text
        else:
            content = text + " " * padding

        return f"{Theme.VERTICAL} {content} {Theme.VERTICAL}"

    @staticmethod
    def divider_light() -> str:
        return Theme.dim("·" * Theme.WIDTH)

    @staticmethod
    def section_header(title: str) -> None:
        print()
        print(UI.box_top())
        print(UI.box_line(Theme.bold(title), "center"))
        print(UI.box_bottom())


class BayesianCLI:
    """Interactive command-line interface for Bayesian calculations."""

    VERSION = "1.0.0"

    def __init__(self):
        """Initialize the CLI with a calculator instance."""
        self.calculator = BayesianCalculator(precision=6)
        self.running = True

    def run(self):
        """Main loop for the CLI."""
        self.print_header()

        while self.running:
            self.print_menu()
            choice = self.get_input(f"\n  {Theme.accent('>')} ").strip()

            actions = {
                "1": self.basic_bayes_theorem,
                "2": self.bayes_with_complement,
                "3": self.multiple_hypotheses,
                "4": self.sequential_update,
                "5": self.probability_odds_conversion,
                "6": self.bayes_factor_calculation,
                "7": self.show_examples,
                "8": self.exit_app,
            }

            action = actions.get(choice)
            if action:
                action()
            else:
                print(f"\n  {Theme.error('Invalid choice.')} Please enter 1-8.")

    def exit_app(self):
        """Exit the application gracefully."""
        self.running = False
        print()
        print(UI.divider_light())
        print(f"\n  {Theme.dim('Thanks for using Bayesian Calculator.')}\n")

    def print_header(self):
        """Print the application header."""
        print()
        print(UI.box_top())
        print(UI.box_line())
        print(UI.box_line(Theme.bold("Bayesian Calculator"), "center"))
        print(UI.box_line(Theme.dim(f"v{self.VERSION}"), "center"))
        print(UI.box_line())
        print(UI.box_bottom())
        print()
        bayes_msg = "Probability calculations powered by Bayes' theorem"
        print(f"  {Theme.dim(bayes_msg)}")

    def print_menu(self):
        """Print the main menu."""
        print()
        print(UI.divider_light())
        print()

        options = [
            ("1", "Basic Bayes' theorem"),
            ("2", "Auto-calculate marginal"),
            ("3", "Multiple hypotheses"),
            ("4", "Sequential update"),
            ("5", "Probability/odds conversion"),
            ("6", "Bayes factor"),
            ("7", "View examples"),
            ("8", "Exit"),
        ]

        for num, label in options:
            if num == "8":
                print(f"  {Theme.dim(num + '.')} {Theme.dim(label)}")
            else:
                print(f"  {Theme.accent(num + '.')} {label}")

    def print_result_box(self, title: str, results: list):
        """Print a formatted result box."""
        print()
        print(UI.box_top())
        print(UI.box_line(Theme.success(title), "center"))
        print(UI.box_divider())
        for label, value in results:
            line = f"{label}: {Theme.highlight(value)}"
            print(UI.box_line(line))
        print(UI.box_bottom())

    def basic_bayes_theorem(self):
        """Calculate using basic Bayes' theorem."""
        UI.section_header("Basic Bayes' Theorem")

        print()
        print(f"  {Theme.dim('P(A|B) = P(B|A) × P(A) / P(B)')}")
        print()
        print(f"  {Theme.dim('Enter probabilities as decimals (0.5) or percentages (50%)')}")

        try:
            prior = self.get_probability("\n  P(A) prior probability: ")
            likelihood = self.get_probability("  P(B|A) likelihood: ")
            marginal = self.get_probability("  P(B) marginal: ")

            posterior = self.calculator.bayes_theorem(prior, likelihood, marginal)

            self.print_result_box("Result", [
                ("P(A|B)", self.calculator.format_result(posterior)),
                ("As percentage", self.calculator.format_result(posterior, as_percentage=True, decimal_places=2)),
            ])

        except ValueError as e:
            print(f"\n  {Theme.error('Error:')} {e}")
        except KeyboardInterrupt:
            print(f"\n\n  {Theme.dim('Cancelled.')}")

    def bayes_with_complement(self):
        """Calculate Bayes' theorem with automatic marginal calculation."""
        UI.section_header("Bayes' Theorem (Auto-Marginal)")

        print()
        print(f"  {Theme.dim('The marginal P(B) will be calculated automatically')}")
        print(f"  {Theme.dim('using the law of total probability.')}")

        try:
            prior = self.get_probability("\n  P(A) prior: ")
            likelihood = self.get_probability("  P(B|A) likelihood if A: ")
            likelihood_comp = self.get_probability("  P(B|~A) likelihood if not A: ")

            marginal = self.calculator.marginal_probability(prior, likelihood, likelihood_comp)
            posterior = self.calculator.bayes_theorem_with_complement(
                prior, likelihood, likelihood_comp
            )

            self.print_result_box("Results", [
                ("Marginal P(B)", self.calculator.format_result(marginal, as_percentage=True, decimal_places=2)),
                ("Posterior P(A|B)", self.calculator.format_result(posterior)),
                ("As percentage", self.calculator.format_result(posterior, as_percentage=True, decimal_places=2)),
            ])

        except ValueError as e:
            print(f"\n  {Theme.error('Error:')} {e}")
        except KeyboardInterrupt:
            print(f"\n\n  {Theme.dim('Cancelled.')}")

    def multiple_hypotheses(self):
        """Calculate posteriors for multiple hypotheses."""
        UI.section_header("Multiple Hypotheses")

        print()
        print(f"  {Theme.dim('Calculate posteriors for mutually exclusive hypotheses.')}")

        try:
            num = self.get_integer("\n  Number of hypotheses (2-20): ", min_val=2, max_val=20)

            priors = []
            likelihoods = []

            print(f"\n  {Theme.dim('Enter prior probabilities (should sum to 1.0):')}")
            for i in range(num):
                prior = self.get_probability(f"    H{i+1} prior: ")
                priors.append(prior)

            prior_sum = sum(priors)
            if abs(prior_sum - 1.0) > 0.001:
                print(f"\n  {Theme.dim(f'Note: priors sum to {prior_sum:.3f}, normalizing...')}")
                priors = [p / prior_sum for p in priors]

            print(f"\n  {Theme.dim('Enter likelihoods P(E|H) for each hypothesis:')}")
            for i in range(num):
                likelihood = self.get_probability(f"    H{i+1} likelihood: ")
                likelihoods.append(likelihood)

            posteriors = self.calculator.bayes_multiple_hypotheses(priors, likelihoods)

            print()
            print(UI.box_top())
            print(UI.box_line(Theme.success("Posterior Probabilities"), "center"))
            print(UI.box_divider())

            for i, (prior, posterior) in enumerate(zip(priors, posteriors)):
                prior_str = self.calculator.format_result(prior, as_percentage=True, decimal_places=1)
                post_str = self.calculator.format_result(posterior, as_percentage=True, decimal_places=2)
                line = f"H{i+1}: {prior_str} {Theme.dim('->')} {Theme.highlight(post_str)}"
                print(UI.box_line(line))

            print(UI.box_bottom())

        except ValueError as e:
            print(f"\n  {Theme.error('Error:')} {e}")
        except KeyboardInterrupt:
            print(f"\n\n  {Theme.dim('Cancelled.')}")

    def sequential_update(self):
        """Perform sequential Bayesian updates."""
        UI.section_header("Sequential Update")

        print()
        print(f"  {Theme.dim('Update beliefs as new evidence arrives.')}")
        print(f"  {Theme.dim('Each posterior becomes the next prior.')}")

        try:
            initial = self.get_probability("\n  Initial prior: ")
            num = self.get_integer("  Number of evidence pieces (1-10): ", min_val=1, max_val=10)

            likelihoods = []
            complements = []

            for i in range(num):
                print(f"\n  {Theme.dim(f'Evidence {i+1}:')}")
                l = self.get_probability(f"    P(E|H) if hypothesis true: ")
                c = self.get_probability(f"    P(E|~H) if hypothesis false: ")
                likelihoods.append(l)
                complements.append(c)

            posteriors = self.calculator.sequential_update(initial, likelihoods, complements)

            print()
            print(UI.box_top())
            print(UI.box_line(Theme.success("Belief Updates"), "center"))
            print(UI.box_divider())

            init_str = self.calculator.format_result(initial, as_percentage=True, decimal_places=2)
            print(UI.box_line(f"Start: {Theme.highlight(init_str)}"))

            for i, post in enumerate(posteriors):
                post_str = self.calculator.format_result(post, as_percentage=True, decimal_places=2)
                print(UI.box_line(f"After E{i+1}: {Theme.highlight(post_str)}"))

            print(UI.box_bottom())

        except ValueError as e:
            print(f"\n  {Theme.error('Error:')} {e}")
        except KeyboardInterrupt:
            print(f"\n\n  {Theme.dim('Cancelled.')}")

    def probability_odds_conversion(self):
        """Convert between probability and odds."""
        UI.section_header("Probability / Odds Conversion")

        print()
        print(f"  {Theme.accent('1.')} Probability to odds")
        print(f"  {Theme.accent('2.')} Odds to probability")

        choice = self.get_input(f"\n  {Theme.accent('>')} ").strip()

        try:
            if choice == "1":
                prob = self.get_probability("\n  Enter probability: ")
                odds = self.calculator.probability_to_odds(prob)
                prob_str = self.calculator.format_result(prob, as_percentage=True, decimal_places=2)

                self.print_result_box("Conversion", [
                    ("Probability", prob_str),
                    ("Odds", f"{odds:.4f} : 1"),
                ])

            elif choice == "2":
                odds_str = self.get_input("\n  Enter odds (e.g., 3 for 3:1): ")
                odds = float(odds_str)
                prob = self.calculator.odds_to_probability(odds)
                prob_str = self.calculator.format_result(prob, as_percentage=True, decimal_places=2)

                self.print_result_box("Conversion", [
                    ("Odds", f"{odds} : 1"),
                    ("Probability", prob_str),
                ])

            else:
                print(f"\n  {Theme.error('Invalid choice.')}")

        except ValueError as e:
            print(f"\n  {Theme.error('Error:')} {e}")
        except KeyboardInterrupt:
            print(f"\n\n  {Theme.dim('Cancelled.')}")

    def bayes_factor_calculation(self):
        """Calculate Bayes factor."""
        UI.section_header("Bayes Factor")

        print()
        print(f"  {Theme.dim('Compare evidence strength between two hypotheses.')}")
        print(f"  {Theme.dim('BF > 1 favors H1, BF < 1 favors H2')}")

        try:
            l1 = self.get_probability("\n  P(E|H1) likelihood under H1: ")
            l2 = self.get_probability("  P(E|H2) likelihood under H2: ")

            bf = self.calculator.bayes_factor(l1, l2)

            # Interpretation based on Jeffreys' scale
            if bf > 100:
                interpretation = "Decisive for H1"
            elif bf > 30:
                interpretation = "Very strong for H1"
            elif bf > 10:
                interpretation = "Strong for H1"
            elif bf > 3:
                interpretation = "Substantial for H1"
            elif bf > 1:
                interpretation = "Weak for H1"
            elif bf == 1:
                interpretation = "No preference"
            elif bf > 1/3:
                interpretation = "Weak for H2"
            elif bf > 1/10:
                interpretation = "Substantial for H2"
            elif bf > 1/30:
                interpretation = "Strong for H2"
            elif bf > 1/100:
                interpretation = "Very strong for H2"
            else:
                interpretation = "Decisive for H2"

            self.print_result_box("Bayes Factor", [
                ("BF", f"{bf:.4f}"),
                ("Interpretation", interpretation),
            ])

        except ValueError as e:
            print(f"\n  {Theme.error('Error:')} {e}")
        except KeyboardInterrupt:
            print(f"\n\n  {Theme.dim('Cancelled.')}")

    def show_examples(self):
        """Show example problems and solutions."""
        UI.section_header("Examples")

        # Medical test example
        print()
        print(f"  {Theme.bold('Medical Test')}")
        print(f"  {Theme.dim('A disease affects 1% of the population.')}")
        print(f"  {Theme.dim('Test: 90% true positive, 5% false positive.')}")
        print()
        print(f"  If you test positive, what\'s the probability you have it?")

        result = self.calculator.bayes_theorem_with_complement(0.01, 0.90, 0.05)
        print(f"\n  {Theme.dim('->')} {Theme.highlight(self.calculator.format_result(result, as_percentage=True, decimal_places=2))}")

        print()
        print(UI.divider_light())

        # Monty Hall
        print()
        print(f"  {Theme.bold('Monty Hall Problem')}")
        print(f"  {Theme.dim('You pick door 1. Monty opens door 3 (goat).')}")
        print(f"  {Theme.dim('Should you switch to door 2?')}")

        priors = [1/3, 1/3]
        likelihoods = [1/2, 1]
        posteriors = self.calculator.bayes_multiple_hypotheses(priors, likelihoods)

        print()
        print(f"  Door 1: {Theme.highlight(self.calculator.format_result(posteriors[0], as_percentage=True, decimal_places=1))}")
        print(f"  Door 2: {Theme.highlight(self.calculator.format_result(posteriors[1], as_percentage=True, decimal_places=1))}")
        print()
        print(f"  {Theme.success('Yes, switch!')} Switching doubles your odds.")

        self.get_input(f"\n  {Theme.dim('Press Enter to continue...')}")

    def get_probability(self, prompt: str) -> float:
        """Get a probability value from user input."""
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

            print(f"  {Theme.error('Invalid.')} Enter 0-1 or 0%-100%.")

    def get_integer(self, prompt: str, min_val: int = 1, max_val: int = 100) -> int:
        """Get an integer value from user input."""
        while True:
            try:
                value = int(self.get_input(prompt))
                if min_val <= value <= max_val:
                    return value
                print(f"  {Theme.error('Out of range.')} Enter {min_val}-{max_val}.")
            except ValueError:
                print(f"  {Theme.error('Invalid.')} Enter a whole number.")

    def get_input(self, prompt: str) -> str:
        """Get input from user with error handling."""
        try:
            return input(prompt)
        except EOFError:
            print(f"\n\n  {Theme.dim('Goodbye.')}")
            sys.exit(0)


def main():
    """Main entry point for the CLI."""
    try:
        cli = BayesianCLI()
        cli.run()
    except KeyboardInterrupt:
        print(f"\n\n  {Theme.dim('Goodbye.')}")
        sys.exit(0)


if __name__ == "__main__":
    main()
