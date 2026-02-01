import argparse
import os

from colorama import Fore, Style, init

init(autoreset=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-f", "--file", required=True, type=str, help="Name of to read the content"
    )
    parser.add_argument(
        "-n",
        "--number",
        action="store_true",
        help="Add this if you want to add line numbers along with the content of file",
    )

    args = parser.parse_args()
    file = args.file
    number = args.number

    if not (os.path.exists(file)):
        print(f"{Fore.RED}File not found {file}")
        exit(1)

    with open(file, "r") as f:
        for i, line in enumerate(f, start=1):
            if number:
                print(f"{Fore.GREEN}{i:4}|{Style.RESET_ALL}{line}", end="")
            else:
                print(line, end="")
