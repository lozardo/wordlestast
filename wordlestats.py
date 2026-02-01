import json

from userManager import UserManager

# json file of messages extracted by discrub of the wordle bot summarizing the daily results
FILEPATH = ''

# name aliases, in case user changed username or the broken @ gives them a different name once in a while
ALIASES = {"Example1": "example",
           "Example2": "example",
           "otherUser": "User"}

# the manager with given aliases
MANAGER = UserManager(ALIASES)


def extract_message_info(filepath: str, manager: UserManager):
    """adds the info in the given filepath into the userManager

    filepath (str): name of json file extracted using discrub of wordle result messages"""
    with open(filepath, "r", errors="ignore") as file:
        json_info = json.load(file)
    for message_info in json_info:
        message = message_info['content'].replace("ðŸ‘‘ ", "").splitlines()[1:]  # assuming discrub json format
        for info in message:
            tries_taken = info[0]
            if tries_taken == "X":
                tries_taken = "0"
            manager.add_to_users(info.split(" @")[1:], int(tries_taken))


def main():
    extract_message_info(FILEPATH, MANAGER)
    MANAGER.print_stats()

main()
