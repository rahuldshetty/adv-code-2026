import argparse
import subprocess

parser = argparse.ArgumentParser(description="Run advent of code solution for the day on example or input file.")

# Create subcommand
subparsers = parser.add_subparsers(dest="command", required=True, help="Available commands")

# run parser
run_parser = subparsers.add_parser("run", help="Run advent code solution.")
run_parser.add_argument("-d", "--day", help="Day ID", type=int)
run_parser.add_argument("-f","--file", help="Input file to process", choices=['example.txt', 'input.txt'], default='example.txt')
run_parser.add_argument("-p", "--part", help="Solution Part", type=int, default=1)


# boilerplate parser
boilerplate_parser = subparsers.add_parser("new", help="Create new project folder with placeholders for an advent solution.")
boilerplate_parser.add_argument("-d","--day", help="Day ID", type=int)

args = parser.parse_args()

def runner():
    if args.command == "run":
        solution_script = f"day{args.day}.solution"
        input_file = f"day{args.day}/{args.file}"
        subprocess.run([
            "python", "-m", solution_script, input_file, str(args.part)
        ], check=False)

if __name__ == "__main__":
    runner()
