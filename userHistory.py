from itertools import filterfalse
from collections import Counter


class UserHistory:
    """
    A class to save history and information about a user
    """
    def __init__(self, username: str):
        self.username = username
        self.history: list[int] = []

    def add_history(self, guesses_needed: int) -> None:
        """adds a wordle result into the user history

        guesses_needed (int): enter 1-6 for amount of guesses, 0 is failure"""
        self.history.append(guesses_needed)

    @property
    def games_played(self) -> int:
        return len(self.history)

    @property
    def games_lost(self) -> int:
        return len(list(filterfalse(lambda a: a > 0, self.history)))

    @property
    def games_won(self) -> int:
        return self.games_played - self.games_lost

    @property
    def success_rate(self) -> float:
        return round((100 * self.games_won) / self.games_played, 2)

    @property
    def appearances_values(self) -> dict[int, int]:
        return dict(Counter(self.history))

    def get_appearances_for_value(self, value: int) -> int:
        values = self.appearances_values
        if value in values.keys():
            return values[value]
        return 0

    @property
    def avg_guess_amount(self) -> float:
        overall_guesses = sum([value * appearances for value, appearances in self.appearances_values.items()])
        if self.games_won:
            return overall_guesses / self.games_won
        return 0

    def __repr__(self) -> str:
        return str(f"{self.username}: {self.history}\n")
