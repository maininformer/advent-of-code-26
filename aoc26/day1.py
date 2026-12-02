from collections import Counter
from enum import Enum
from functools import reduce
from operator import mul


class Frequency(Enum):
    MOST = "most"
    LEAST = "least"


def day1(frequency: Frequency, path: str = "input_day1.txt") -> int:
    with open(path) as f:
        numbers = [line.strip() for line in f]

    if frequency is Frequency.MOST:
        chosen_tups = Counter(numbers).most_common(3)
    elif frequency is Frequency.LEAST:
        chosen_tups = Counter(numbers).most_common()[:-4:-1]
    else:
        raise ValueError(
            f"Frequency must be one of 'Frequency.MOST' or 'Frequency.LEAST'; received: {frequency}"
        )

    return reduce(mul, (int(num) for num, _ in chosen_tups), 1)
