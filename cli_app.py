import argparse


def main() -> None:
    name = input("Enter your name: ").strip()
    if not name:
        name = "World"

    loud = input("Use uppercase? (y/n): ").strip().lower()
    greeting = f"Hello, {name}!"

    if loud in ("y", "yes"):
        greeting = greeting.upper()

    print(greeting)


if __name__ == "__main__":
    main()
