def perilous_pier(part_num, input_data):
    file = open(input_data)
    file_contents = file.read()

    total = 0
    queue = []

    if part_num == 1:
        # take each line and check to see its minumim cost
        for barcode in file_contents.split():
            min_sequence = check_for_minimum_sequence(barcode)
            total += min_sequence
    elif part_num == 2:
        one_giant_barcode = ''.join(file_contents.split())
        # print(len(one_giant_barcode))
        total = check_for_minimum_sequence(one_giant_barcode)
        
    return total

def check_for_minimum_sequence(full_barcode):
    segment_length = 1

    while segment_length < len(full_barcode):
        segment_valid = True
        for i in range(segment_length):
            comparing = set()
            for segment_mod_of_barcode_index in range(i, len(full_barcode), segment_length):
                comparing.add(full_barcode[segment_mod_of_barcode_index])
            if "?" in comparing:
                comparing.remove("?")
            if len(comparing) > 1:
                segment_valid = False
            comparing.clear()
        if segment_valid == True:
            return segment_length
        else:
            segment_length+=1
    return len(full_barcode)


part_1 = perilous_pier(1, 'data.txt')
print(part_1)
part_2 = perilous_pier(2, 'data.txt')
print(part_2)