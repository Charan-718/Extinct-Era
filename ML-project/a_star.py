import heapq
import copy

def manhattan(state, goal):
    goal_flat = [tile for row in goal for tile in row]  # Flatten goal state
    return sum(abs(i // 3 - goal_flat.index(val) // 3) + abs(i % 3 - goal_flat.index(val) % 3) for i, val in enumerate([tile for row in state for tile in row]) if val)

def find_blank(state):
    for i, row in enumerate(state):
        for j, val in enumerate(row):
            if val == 0:
                return i, j

def successors(state):
    x, y = find_blank(state)
    moves = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
    for nx, ny in moves:
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = copy.deepcopy(state)
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            yield new_state

def a_star(start, goal):
    open_list = []
    g = {str(start): 0}
    f = {str(start): manhattan(start, goal)}
    came = {}

    heapq.heappush(open_list, (f[str(start)], start))
    
    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while str(current) in came:
                path.append(current)
                current = came[str(current)]
            path.append(start)
            return path[::-1]

        for neigh in successors(current):
            g_neigh = g[str(current)] + 1
            if str(neigh) not in g or g_neigh < g[str(neigh)]:
                came[str(neigh)] = current
                g[str(neigh)] = g_neigh
                f[str(neigh)] = g_neigh + manhattan(neigh, goal)
                heapq.heappush(open_list, (f[str(neigh)], neigh))

    return None

# Test
start = [[1, 2, 3], [4, 0, 5], [6, 7, 8]]
goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
solution = a_star(start, goal)

if solution:
    for step in solution:
        print("\n".join(map(str, step)), "\n")
else:
    print("No solution!")
