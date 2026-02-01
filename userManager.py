from userHistory import UserHistory


class UserManager:
    """manages information for several users, identifying them by username"""

    def __init__(self, name_aliases: dict[str, str] = None):
        """name_aliases (dict[str:str]): alias for a user

        in case of name_aliases['CBA'] = 'ABC', the name 'CBA' will point towards User 'ABC'"""
        if name_aliases is None:
            name_aliases = []
        self.users: dict[str, UserHistory] = {}
        self.name_aliases = name_aliases

    def __user(self, username: str) -> UserHistory:
        if username in self.name_aliases:
            username = self.name_aliases[username]
        if username not in self.users.keys():
            self.users[username] = UserHistory(username)
        return self.users[username]

    def add_to_user(self, username: str, amount: int) -> None:
        self.__user(username).add_history(amount)

    def add_to_users(self, usernames: list[str], amount) -> None:
        for username in usernames:
            self.add_to_user(username, amount)

    def print_stats(self):
        for user in self.users.values():
            print(f"{user.username}:\tplayed - {user.games_played}, success rate - {user.success_rate}%, avg guesses - {user.avg_guess_amount}"
                  f"\n\tx/6 - {user.games_lost}\n\t"
                  f"{'\n\t'.join([f"{i}/6 - {user.get_appearances_for_value(i)}" for i in range(1, 7)])}")

    def __repr__(self) -> str:
        return str(self.users)
