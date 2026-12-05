import math
from itertools import product 
from functools import reduce

def rhythmic_factory(part_1_or_2, data_file):
    file = open(data_file)
    file_contents = file.read()

    raw_buttons = file_contents.split()
    buttons = list(map(lambda b: b[1:-1], raw_buttons))
    if (part_1_or_2 == 1):
        all_possible_permutations = []
        all_possible_permutations = list(product(buttons, repeat=3))
        # this didn't work for part 2 -- only went up to the number of buttons
            # elif (part_1_or_2 == 2):
                # all_possible_permutations = [list(perm) for rep in range(1, len(buttons)+1) for perm in product(buttons, repeat=rep)]
        solution_possibilities = {}
        for permutation in all_possible_permutations:
            # print(permutation)
            result = 0
            for button in permutation:
                result = push_button(button, result)
            if result not in solution_possibilities:
                solution_possibilities[result] = [permutation]
            else:
                solution_possibilities[result].append(permutation)
        return reduce(lambda acc, val: acc + (val), solution_possibilities.keys())
    elif (part_1_or_2 == 2):
        queue = []
        already_computed = { 0 }

        for button in buttons:
            queue.append([button, 0])
        
        while len(queue) > 0:
            # print(len(already_computed))
            # print(queue)
            [current_button, current_value] = queue.pop(0)
            test_value = push_button(current_button, current_value)
            if test_value <= 9999 and test_value not in already_computed:
                already_computed.add(test_value)
                for button in buttons:
                    queue.append([button, test_value])

        return reduce(lambda acc, val: acc + (val), already_computed)

def push_button(button, value):
    if "*" in button:
        return multiply(value, int(button[1:]))
    elif "/" in button:
        return divide(value, int(button[1:]))
    elif "->" in button:
        (a, b) = button.split("->")
        return replace(value, a, b)
    elif button == "oct":
        return octal(value)
    elif button == "bksp":
        return bksp(value)
    else:
        return append(value, button)

def multiply(start_value, value):
    return start_value * value

def divide(start_value, value):
    return int(math.floor(int(start_value) / value))

def replace(start_value, what_to_replace, replace_with):
    return int(str(start_value).replace(what_to_replace, replace_with))

def octal(start_value):
    return int(format(int(start_value), 'o'))

def bksp(start_value):
    if len(str(start_value)) == 1:
        return 0
    else:
        return int(str(start_value)[:-1])

def append(start_value, value):
    return int(str(start_value) + value)
        

part1 = rhythmic_factory(1, 'data.txt')
part2 = rhythmic_factory(2, 'data.txt')

print(part1)
print(part2)

