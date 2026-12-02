file = open('data.txt')
file_contents = file.read()

container_ids = file_contents.split()
    
def dusty_shed(container_ids, part2_flag):
    map = {}
    for id in container_ids:
        if id in map:
            map[id] += 1
        else:
            map[id] = 1

    sorted_map = {key: value for key, value in sorted(map.items(), key = lambda item: item[1], reverse=(part2_flag == False))}
    
    sorted_ids = list(sorted_map.keys())
    solution = int(sorted_ids[0]) * int(sorted_ids[1]) * int(sorted_ids[2])

    return solution

part1_solution = dusty_shed(container_ids, False)
part2_solution = dusty_shed(container_ids, True)

print("part1_solution", part1_solution)
print("part2_solution", part2_solution)

file.close()