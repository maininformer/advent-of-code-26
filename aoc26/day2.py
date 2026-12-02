from collections import Counter

def make_lookup():
    # The distance looks like this:
    #     r o y g b v
    #    -----------
    # r | 0 1 2 3 4 5
    # o | 5 0 1 2 3 4
    # y | 4 5 0 1 2 3
    # g | 3 4 5 0 1 2
    # b | 2 3 4 5 0 1
    # v | 1 2 3 4 5 0
    #
    # It looks like numbers wrap around.
    # The formula that came to me in a vision
    # is (row + column) mod 6, if row goes up in 5s
    # meaning:
    # o -> r = (5 + 0) % 6 = 5
    # y -> r = (10 + 0) % 6 = 4
    # y -> o = (10 + 1) % 6 = 5
    # 
    # so when enumerating rows, we go up by 5s
    keys = ['r', 'o', 'y', 'g', 'b', 'v']

    lookup = {}
    for row, outer_key in zip(range(0, 30, 5), keys): 
        lookup[outer_key] = {}
        for col, inner_key in enumerate(keys): 
            # only if the two keys are different our table holds. 
            # otherwise, we need to put 6. Our table correctly assumes
            # between r and r there is 0 distance and the math works
            # but in the program, rr means from this r to next, which is 6
            value = (row + col) % 6 if inner_key != outer_key else 6
            lookup[outer_key][inner_key] = value

    return lookup

def day2_1(seq: str):
    lookup = make_lookup()
    res = 0
    state = 'r'
    for next_state in seq:
        res += lookup[state][next_state]
        state = next_state
    return res

def day2_2(seq: str):
    # since the robot always starts at 'r', the best starting is 'r'
    # and then 'v' and 'b' etc. So it is reverse of oygbv except r, 
    # so just skip the first r, and put one in the end and reverse all
    max_keys = reversed(['o', 'y', 'g', 'b', 'v', 'r'])
    counted = Counter(seq)
    sorted_ = ''
    for letter in max_keys:
        sorted_ += letter * counted[letter]
    return day2_1(sorted_)


if __name__ == '__main__':
    with open('input_day2.txt') as f:
        seq = f.read().strip()
    print(f"Part 1: {day2_1(seq)}")
    print(f"Part 2: {day2_2(seq)}")
