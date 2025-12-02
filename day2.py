from get_input_data import get_input_data

data = get_input_data(2025, 2)
data = data[0].split(",")

# data = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
# data = data.split(",")

score1 = 0
score2 = 0

# Check conditions of first problem
for limits_str in data:
    limits = limits_str.split("-")
    for num in range(int(limits[0]), int(limits[1]) + 1):
        value = str(num)
        # If its not an even number of digits, must be valid
        if len(value) % 2 != 0:
            continue

        if value[0 : int(len(value) / 2)] == value[int(len(value) / 2) :]:
            score1 += num

# Try again, but for second problem
for limits_str in data:
    limits = limits_str.split("-")
    for num in range(int(limits[0]), int(limits[1]) + 1):
        is_invalid = False
        value = str(num)

        # For each chunk of digits (first digit, first two digits, etc)
        # we want to see if that pattern repeats
        for n in range(1, int(len(value) / 2) + 1):
            # If chunk length isn't a divisor of length, give up
            if len(value) % n != 0:
                continue

            # Let's see if it repeats for the whole string
            pattern = value[0:n]
            for i in range(0, len(value) - n, n):
                key1 = value[i : i + len(pattern)]
                key2 = value[i + len(pattern) : i + 2 * len(pattern)]
                if key1 != key2:
                    break

                # If we got this far, it must be a pattern
                if i == len(value) - (2 * n):
                    is_invalid = True

        if is_invalid:
            score2 += num


print(score1, score2)
