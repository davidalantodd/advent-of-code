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
            min_sequence = check_for_minimum_sequence_bfs(barcode)
            total += min_sequence
    elif part_num == 2:
        one_giant_barcode = ''.join(file_contents.split())
        # print(len(one_giant_barcode))
        total = check_for_minimum_sequence_bfs(one_giant_barcode)
        
    return total

def check_for_minimum_sequence_bfs(full_barcode):
    queue = []
    index = 0
    #push the first to start
    curr_color = full_barcode[0]
    if curr_color != '?':
        queue.append(curr_color)
    else:
        for letter in letters:
            queue.append(letter)
    
    #iterate thru every letter and pop off queue until empty
    while (len(queue) > 0):
        curr_sequence = queue.pop(0)
        print(curr_sequence)
        if check_if_curr_sequence_is_match(full_barcode, curr_sequence):
            # print('hi')
            return len(curr_sequence)
        else:
            if (len(curr_sequence) < len(full_barcode)):
                # now add all of nodes on next level from this path 
                curr_color = full_barcode[len(curr_sequence)]
                if curr_color != '?':
                    queue.append(curr_sequence + curr_color)
                else:
                    for letter in letters:
                        queue.append(curr_sequence + letter)
            else:
                return len(full_barcode)
       
def check_if_curr_sequence_is_match(barcode, curr_instruction_sequence):
    num_to_multiply_by = math.floor(len(barcode) / len(curr_instruction_sequence))
    remainder_to_add = len(barcode) % len(curr_instruction_sequence)
    
    test_instruction_sequence = curr_instruction_sequence * num_to_multiply_by
    if remainder_to_add > 0:
        test_instruction_sequence += curr_instruction_sequence[0:remainder_to_add]
    
    # check if match
    if check_if_possible_match_with_string_subs_for_question_marks(test_instruction_sequence, barcode):
        # if it's a match, you found a winner!
        # print(curr_instruction_sequence + '!')
        return True
    else:
        # if not, move on to adding the next letter
        return False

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





# queue

# index 0
# push on the possible onto queue
    # either 'r' or 'r,o,y,g,b,v'
# check if there is any in queue
    # if so, pop off the first, and check it
    # if not a fit, push the next one onto the queue
    # keep checking until the queue is empty
# loop to next in the pointer, index ++
