path_keys = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

path_keys_part2_order = {
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
    'r': 6
}

def fulminating_farmland(part_num, data_file):
    file = open(data_file)
    file_contents = file.read()

    path_length = 0

    waypoint_array = file_contents

    # part2: reorder so the rs are always first, and then its reverse rainbow order to make the largest jumps
    if part_num == 2:
        waypoint_array = sorted(waypoint_array, key = lambda item: path_keys_part2_order[item], reverse=True)

    for index, waypoint in enumerate(waypoint_array):
        if index == 0:
            path_length += path_keys[waypoint]
            if waypoint == 'r':
                path_length += 6
        else:
            prev_waypoint = waypoint_array[index-1]
            diff_between_this_and_prev_waypoint = path_keys[waypoint] - path_keys[waypoint_array[index-1]]
            if (diff_between_this_and_prev_waypoint > 0):
                path_length += diff_between_this_and_prev_waypoint
            else:
                path_length += (diff_between_this_and_prev_waypoint + 6)

    file.close()
    return path_length

part1 = fulminating_farmland(1, "data.txt")
part2 = fulminating_farmland(2, "data.txt")

print("part1", part1)
print("part2", part2)
