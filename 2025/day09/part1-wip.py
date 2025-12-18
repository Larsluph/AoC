from itertools import combinations

with open('input.txt', 'r', encoding='ascii') as f:
    raw_lines = f.readlines()

red_corners: list[tuple[int, int]] = []
for line in raw_lines:
    x, y = map(int, line.strip().split(','))
    red_corners.append((x, y))
# print(red_corners)

max_edge = red_corners[0]
for corner in red_corners:
    max_edge = (max(max_edge[0], corner[0]), max(max_edge[1], corner[1]))

def get_rect_area(corner1: tuple[int, int], corner2: tuple[int, int]):
    x1, y1 = corner1
    x2, y2 = corner2
    dx = abs(x1 - x2) + 1
    dy = abs(y1 - y2) + 1
    return dx * dy

# print(red_corners[:2])
# print(get_rect_area(red_corners[0], red_corners[1]))

edge_corners: dict[str, tuple[tuple[int, int], int]] = {
    'NW': None,
    'NE': None,
    'SW': None,
    'SE': None,
}

edge_keys = ['NW', 'NE', 'SW', 'SE']
for red_corner in red_corners:
    edge_dist = [
        get_rect_area((0, 0), red_corner),
        get_rect_area((max_edge[0], 0), red_corner),
        get_rect_area((0, max_edge[1]), red_corner),
        get_rect_area(max_edge, red_corner)
    ]

    for key, dist in zip(edge_keys, edge_dist):
        if (cur_val := edge_corners[key]) is None or dist < cur_val[1]:
            edge_corners[key] = (red_corner, dist)

max_area = 0

for combination in combinations(map(lambda x: x[0], edge_corners.values()), 2):
    max_area = max(max_area, get_rect_area(*combination))
    print(max_area, combination)

print(max_area)

# too low: 2507949948
