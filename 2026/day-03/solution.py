def foggy_forest(part1_or_2, data_file):
    file = open(data_file)
    file_contents = file.read()

    grid = file_contents.split("\n")

    number_of_squares = 0
    tree_indices = set()
    unique_squares = set()
    
    # start with each (loop thru whole grid)
    for row_index, line in enumerate(grid):
        for col_index, char in enumerate(line):
            # print(row_index, col_index, char)

            # if tree, go right until you find another tree
            if (char == "#"):
                if (part1_or_2 == 1):
                    number_of_squares += traverse_right_to_check_for_tree(row_index, col_index, grid)
                elif (part1_or_2 == 2):
                    tree_indices.add(str(row_index) + ',' + str(col_index))

    if (part1_or_2 == 2):
        # go through each index that has a tree, and compare to the others
        for index_pair in tree_indices:
            for index_pair_to_compare in tree_indices:
                if (index_pair != index_pair_to_compare):
                    square_signature = check_if_reg_or_rotated_square_exists(index_pair, grid, index_pair_to_compare)
                    if (square_signature is not None):
                        unique_squares.add(";".join(square_signature))
        number_of_squares = len(unique_squares)
        # print(unique_squares)
    
    return number_of_squares

def traverse_right_to_check_for_tree(row_index, col_index, grid):
    squares_from_this_index = 0
    current_col_index_top_right = col_index+1
    while (current_col_index_top_right < len(grid[row_index])):
        if (grid[row_index][current_col_index_top_right] == "#"):
            if check_if_square_exists(row_index, col_index, grid, current_col_index_top_right):
                squares_from_this_index += 1
        current_col_index_top_right += 1
    return squares_from_this_index


def check_if_square_exists(row_index, col_index, grid, current_col_index_top_right):
    distance = current_col_index_top_right - col_index

    bottom_left_row = row_index + distance
    bottom_left_col = col_index
    bottom_right_row = row_index + distance
    bottom_right_col = col_index + distance

    if ((row_index + distance) < len(grid)):
        if (grid[bottom_left_row][bottom_left_col] == "#" and grid[bottom_right_row][bottom_right_col] == "#"):
            return True

    return False

def check_if_reg_or_rotated_square_exists(index_pair, grid, index_pair_to_compare):  
    # if you can do "row diff and col diff again and find another"
    first_row_index = index_pair.split(',')[0]
    first_col_index = index_pair.split(',')[1]
    second_row_index = index_pair_to_compare.split(',')[0]
    second_col_index = index_pair_to_compare.split(',')[1]
    
    # find diff in row and diff in col
    row_diff = int(second_row_index) - int(first_row_index)
    col_diff = int(second_col_index) - int(first_col_index)

    third_index_is_tree = False
    # then row+(diff col), col-(diff row)
    third_row_index = int(second_row_index) + col_diff
    third_col_index = int(second_col_index) - row_diff
    if ((third_row_index < len(grid)) and (third_row_index >= 0) and (third_col_index >= 0) and (third_col_index < len(grid[third_row_index]))):
        if (grid[third_row_index][third_col_index] == '#'):
            third_index_is_tree = True
        
    fourth_index_is_tree = False
    # then from THERE, you do row diff and coll diff again, you got a square
    # row-(diff row), col-(diff col)
    # if those two others exist as trees, it's a square
    fourth_row_index = third_row_index - row_diff
    fourth_col_index = third_col_index - col_diff
    if ((fourth_row_index < len(grid)) and (fourth_row_index >= 0) and (fourth_col_index >= 0) and (fourth_col_index < len(grid[fourth_row_index]))):
        if (grid[fourth_row_index][fourth_col_index] == '#'):
            fourth_index_is_tree = True

    if third_index_is_tree and fourth_index_is_tree:
        sort_the_indicies_for_signature = []
        sort_the_indicies_for_signature.append(str(first_row_index) + "," + str(first_col_index))
        sort_the_indicies_for_signature.append(str(second_row_index) + "," + str(second_col_index))
        sort_the_indicies_for_signature.append(str(third_row_index) + "," + str(third_col_index))
        sort_the_indicies_for_signature.append(str(fourth_row_index) + "," + str(fourth_col_index))
        sort_the_indicies_for_signature.sort()
        return sort_the_indicies_for_signature

    return None


part1 = foggy_forest(1, 'data.txt')
part2 = foggy_forest(2, 'data.txt')

print(part1)
print(part2)