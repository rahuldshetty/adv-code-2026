import operator
from collections import Counter
from functools import reduce

from commons import PARSE_ENUM_TYPE, parse_args, parse_file


def solution(file_input:str, part:int = 1):
    input_numbers = parse_file(file_input, PARSE_ENUM_TYPE.NUMBERS)
    print("Total elements:", len(input_numbers))
    counters = Counter(input_numbers)

    if part == 1:
        most_commons_3 = counters.most_common(3)
        result = reduce(operator.mul, [x[0] for x in most_commons_3] ,1)
        print("Final Result:", result)
    elif part == 2:
        all_items = counters.items()
        least_common_3 = sorted(all_items, key=lambda x:x[1])[:3]
        result = reduce(operator.mul, [x[0] for x in least_common_3] ,1)
        print("Final Result:", result)


if __name__ == "__main__":
    file, part = parse_args()
    solution(file, int(part))
