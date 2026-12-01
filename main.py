from collections import Counter
from enum import Enum
from functools import reduce
from operator import mul

class Frequency(Enum):
    MOST = "most"
    LEAST = "least"

def day1(frequency: Frequency):
    with open('input.txt') as f:
        numbers = f.readlines()
    numbers = map(lambda n: n.strip(), numbers)

    chosen_tups = []
    if frequency is Frequency.MOST:
        chosen_tups =  Counter(numbers).most_common(3)
    elif frequency is Frequency.LEAST:
        chosen_tups = Counter(numbers).most_common()[:-4:-1]
    else:
        raise ValueError(f"Frequency must be one of 'Frequency.MOST' or 'Frequency.LEAST'; received: {frequency}")

    chosen_nums = map(lambda t: int(t[0]), chosen_tups)
    return reduce(mul, chosen_nums, 1)


def test():
    assert day1("most") == 136963232


if __name__ == '__main__':
    print(day1(Frequency.MOST))
    print(day1(Frequency.LEAST))



