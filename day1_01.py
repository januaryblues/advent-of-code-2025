import pandas as pd

from get_input_data import get_input_data


def get_int_from_rot(rot_str):
    abs = int(rot_str[1:])

    # If its an R its positive
    if rot_str[0] == "R":
        return abs

    # Else its a negative
    return -abs


def get_modulo_rotation(rot_int, den=100):
    # Can't use python modulo here because negative numbers
    # so calculate manually
    return rot_int - int(rot_int / den) * den


def map_to_rotary_dial(raw_pos):
    # Now I use python modulo, for some reason...
    return raw_pos % 100


data = get_input_data(2025, 1)
# data = pd.Series(["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"])

pos = 50
zero_hits = 0
zero_passes = 0
full_rots = 0
for rot in data:
    # Convert string to rotation value
    rot_int = get_int_from_rot(rot)

    # If we have a big number, account for all the full
    # rotations
    full_rots += abs(int(rot_int / 100))

    # Calculate our 'raw' position, in natural numbers
    diff = get_modulo_rotation(rot_int)
    raw_pos = pos + diff

    # If raw pos has exceed limits of dial, count a click
    # past 0
    if pos != 0 and (raw_pos > 100 or raw_pos < 0):
        zero_passes += 1

    # Calculate final position, add to score if its 0
    pos = map_to_rotary_dial(raw_pos)
    if pos == 0:
        zero_hits += 1

    print(
        f"rot: {rot}, rot_int:{rot_int} diff: {diff}, "
        f"raw_pos:{raw_pos}, full_rots:{full_rots}, pos:{pos}"
    )

score_1 = zero_hits
score_2 = zero_hits + zero_passes + full_rots

print(score_1, score_2)
