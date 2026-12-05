import math

letters = [
    'r',
    'o',
    'y',
    'g',
    'b',
    'v'
]

def perilous_pier(part_num, input_data):
    file = open(input_data)
    file_contents = file.read()

    total = 0
    queue = []

    if part_num == 1:
        # take each line and check to see its minumim cost
        for barcode in file_contents.split():
            possible_instructions = check_for_minimum_sequence_return_all_possible(barcode, barcode, '')
            # print(possible_instructions)
            possible_instructions = list(filter(lambda x: x != -1, possible_instructions))
            possible_instructions.sort()

            #then add them all together
            if len(possible_instructions) > 0:
                total += possible_instructions[0]
            else:
                total += len(barcode)
    elif part_num == 2:
        one_giant_barcode = ''.join(file_contents.split())
        print(len(one_giant_barcode))
        possible_instructions = check_for_minimum_sequence_return_all_possible(one_giant_barcode, one_giant_barcode, '')
        possible_instructions.sort()
        if len(possible_instructions) > 0:
            total += possible_instructions[0]
        else:
            total += len(one_giant_barcode)

    return total

def check_for_minimum_sequence_return_all_possible(full_barcode, rest_of_barcode, curr_instruction_sequence):
    print('check_for_minimum_sequence_return_all_possible', len(rest_of_barcode), curr_instruction_sequence)
    # print(curr_instruction_sequence, rest_of_barcode)
    # go letter by letter, start with trying one
    # print(len(rest_of_barcode))
    if len(rest_of_barcode) > 0:
        curr_color = rest_of_barcode[0]
        rest_of_barcode = rest_of_barcode[1:]
        if curr_color != '?':
            # if the new letter is a letter, use that letter, multiply the whole thing to repeat the string by the length of string / (floor) length of substring, then add the % remainder to the end of the substring
            curr_instruction_sequence += curr_color
            result = check_if_curr_sequence_is_match(curr_color, full_barcode, curr_instruction_sequence)
            # print('result', result)

            if result != -1:
                print(result)
                return [result]
            else:
                return [*check_for_minimum_sequence_return_all_possible(full_barcode, rest_of_barcode, curr_instruction_sequence)]

        else:
            # ifthe new letter is a ?, then you need to try all roygbv before adding another

            #loop through, and check all 6
            # for letter in letters:
            result_r = check_if_curr_sequence_is_match(curr_color, full_barcode, curr_instruction_sequence + 'r')
            result_o = check_if_curr_sequence_is_match(curr_color, full_barcode, curr_instruction_sequence + 'o')
            result_y = check_if_curr_sequence_is_match(curr_color, full_barcode, curr_instruction_sequence + 'y')
            result_g = check_if_curr_sequence_is_match(curr_color, full_barcode, curr_instruction_sequence + 'g')
            result_b = check_if_curr_sequence_is_match(curr_color, full_barcode, curr_instruction_sequence + 'b')
            result_v = check_if_curr_sequence_is_match(curr_color, full_barcode, curr_instruction_sequence + 'v')

            if result_r != -1:
                print(result_r)
                return [result_r]
            elif result_o != -1:
                print(result_o)
                return [result_o]
            elif result_y != -1:
                print(result_y)
                return [result_y]
            elif result_g != -1:
                print(result_g)
                return [result_g]
            elif result_b != -1:
                print(result_b)
                return [result_b]
            elif result_v != -1:
                print(result_v)
                return [result_v]
            else:
                return [
                        *check_for_minimum_sequence_return_all_possible(full_barcode, rest_of_barcode, curr_instruction_sequence + 'r'),
                        *check_for_minimum_sequence_return_all_possible(full_barcode, rest_of_barcode, curr_instruction_sequence + 'o'),
                        *check_for_minimum_sequence_return_all_possible(full_barcode, rest_of_barcode, curr_instruction_sequence + 'y'),
                        *check_for_minimum_sequence_return_all_possible(full_barcode, rest_of_barcode, curr_instruction_sequence + 'g'),
                        *check_for_minimum_sequence_return_all_possible(full_barcode, rest_of_barcode, curr_instruction_sequence + 'b'),
                        *check_for_minimum_sequence_return_all_possible(full_barcode, rest_of_barcode, curr_instruction_sequence + 'v'),
                    ]
        
    else:
        return [-1]
        #if you get to the very end, it will likely just be the length of the full string

        #then return the length of the substring

def check_if_curr_sequence_is_match(curr_color, barcode, curr_instruction_sequence):
    num_to_multiply_by = math.floor(len(barcode) / len(curr_instruction_sequence))
    remainder_to_add = len(barcode) % len(curr_instruction_sequence)
    
    test_instruction_sequence = curr_instruction_sequence * num_to_multiply_by
    if remainder_to_add > 0:
        test_instruction_sequence += curr_instruction_sequence[0:remainder_to_add]
    
    # check if match
    if check_if_possible_match_with_string_subs_for_question_marks(test_instruction_sequence, barcode):
        # if it's a match, you found a winner!
        # print(curr_instruction_sequence + '!')
        return len(curr_instruction_sequence)
    else:
        # if not, move on to adding the next letter
        return -1

def check_if_possible_match_with_string_subs_for_question_marks(test_instruction_sequence, barcode):
    if '?' not in barcode:
        return test_instruction_sequence == barcode
    else:
        indexes = [i for i, char in enumerate(barcode) if char == '?']
        for index in indexes:
            list_version = list(test_instruction_sequence)
            list_version[index] = '?'
            test_instruction_sequence = ''.join(list_version)
        # print('test_instruction_sequence', test_instruction_sequence, 'barcode', barcode)
        return test_instruction_sequence == barcode

# part_1 = perilous_pier(1, 'example.txt')
# print(part_1)
part_2 = perilous_pier(2, 'example.txt')
print(part_2)





# 