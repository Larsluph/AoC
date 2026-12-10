from itertools import permutations

from common import Microwave

class Day5:
    def __init__(self, input_file: str):
        with open(input_file, encoding='ascii') as f:
            instructions = f.read().strip().split()

        self.tokens = ([None] + [Microwave.tokenize(instruction) for instruction in instructions]) * 3

    def run(self):
        possible_outputs = set()
        for combination in permutations(self.tokens, 3):
            microwave = Microwave()
            for token in combination:
                if token is not None:
                    microwave.process_token(*token)
            possible_outputs.add(microwave.value)

        print(possible_outputs)
        total_sum = 0
        for output in possible_outputs:
            total_sum += output
        print(total_sum)
        return possible_outputs, total_sum

if __name__ == '__main__':
    Day5('input.txt').run()
