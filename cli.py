import argparse
from quiz import run_quiz
from scores import top_scores


def main():
    parser = argparse.ArgumentParser(description="CLI tool")
    parser.add_argument("--scores", action="store_true", help="Show the top 10 scores")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("quiz", help="Run the quiz")

    args = parser.parse_args()

    if args.scores:
        for rank, entry in enumerate(top_scores(10), start=1):
            print(f"{rank}. {entry['name']} — {entry['points']}")
        return

    if args.command == "quiz":
        run_quiz()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
