from aoc_2026_common import open_wrapper

IS_TEST = False

""" Colours and their associated numbers """
COLOURS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def run_program(instructions: str) -> int:
    """
    Runs the instructions

    Each character in the instructions sequence represents a position in the colour
    red (r=0), orange (o=1) , yellow (y=2), green (g=3), blue (b=4), violet (v=5). Sequence repeats
    back to red after violet.

    Counts the number of steps to move from the current position to each position denoted in the instruction
    sequence. Starting position is always r(0).

    Args:
        instructions (str): The instructions to run
    Returns:
        int: the number of steps to move from the current position to each position denoted in the instruction sequence
    """
    modulus = len(COLOURS.keys())
    start_pos = COLOURS["r"]
    cur_pos = start_pos
    total_steps = 0

    # loop through instructions string
    for char in instructions:
        next_pos = COLOURS[char]

        # calculate steps required to get to the next position
        steps_required = ((next_pos - cur_pos -1) % modulus) + 1

        # add number of steps to counter
        total_steps += steps_required

        # set the new position
        cur_pos = next_pos

    return total_steps

def main () -> int:
    prog_no = 1

    with open_wrapper(2, IS_TEST) as f:
        while True:
            instructions = f.readline().strip()

            if not instructions: break

            print("Program #", prog_no)
            print(" " * 4, f"Result 1: {run_program(instructions)}")
            print()

            prog_no += 1

    return 0

if __name__ == '__main__':
    main()

