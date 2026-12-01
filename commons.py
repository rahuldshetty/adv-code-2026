import os
import sys
from enum import Enum, auto



class PARSE_ENUM_TYPE(Enum):
    NUMBERS = auto()

def parse_number(value: str):
    if value.isdigit():
        return int(value)
    elif value.isdecimal():
        return float(value)
    raise ValueError("Couldn't parse number: '" + value + "'")

def parse_file(file: str, _type: PARSE_ENUM_TYPE):
    if os.path.exists(file):
        if _type == PARSE_ENUM_TYPE.NUMBERS:
            # file contains numbers in each line
            with open(file, 'r', encoding='utf-8') as f:
                return [
                    parse_number(x) for x in f.read().split()
                ]
        else:
            pass
    raise FileNotFoundError()


def parse_args():
    # parse from first argument
    arguments = sys.argv[1:]
    if len(arguments) == 0:
        raise Exception("File argument missing.")
    return arguments
