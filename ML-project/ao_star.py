def Cost(H, condition, weight=1):
    cost = {}
    # Check if 'AND' is in the condition
    if 'AND' in condition:
        AND_nodes = condition['AND']
        Path_A = ' AND '.join(AND_nodes)
        PathA = sum(H[node] + weight for node in AND_nodes)
        cost[Path_A] = PathA
    # Check if 'OR' is in the condition
    if 'OR' in condition:
        OR_nodes = condition['OR']
        Path_B = ' OR '.join(OR_nodes)
        PathB = min(H[node] + weight for node in OR_nodes)
        cost[Path_B] = PathB
    
    return cost

def update_cost(H, Conditions, weight=1):
    Main_nodes = list(Conditions.keys())
    Main_nodes.reverse()
    least_cost = {}
    
    for key in Main_nodes:
        condition = Conditions[key]
        print(key, ':', Conditions[key], '>>', Cost(H, condition, weight))
        c = Cost(H, condition, weight)
        H[key] = min(c.values())
        least_cost[key] = Cost(H, condition, weight)
    
    return least_cost

def shortest_path(Start, Updated_cost, H):
    Path = Start
    
    if Start in Updated_cost.keys():
        Min_cost = min(Updated_cost[Start].values())
        key = list(Updated_cost[Start].keys())
        values = list(Updated_cost[Start].values())
        Index = values.index(Min_cost)
        Next = key[Index].split()
        
        # Add to path for OR path
        if len(Next) == 1:
            Start = Next[0]
            Path += ' <-- ' + shortest_path(Start, Updated_cost, H)
        
        # Handle the AND path
        else:
            Start = Next[0]
            Path += ' [' + shortest_path(Start, Updated_cost, H) + ']'
            Start = Next[-1]
            Path += shortest_path(Start, Updated_cost, H) + ']'
    
    return Path

# Example Usage
H = {
    'A': -1, 'B': 5, 'C': 2, 'D': 4, 'E': 7, 'F': 9, 'G': 3, 'H': 0,
    'I': 0, 'J': 0
}

Conditions = {
    'A': {'OR': ['B'], 'AND': ['C', 'D']},
    'B': {'OR': ['E', 'F']},
    'C': {'OR': ['G'], 'AND': ['H', 'I']},
    'D': {'OR': ['J']}
}

weight = 1
Updated_cost = update_cost(H, Conditions, weight)
print("Updated Cost:", Updated_cost)
print("*"*63)
print("Shortest path:", shortest_path('A', Updated_cost, H))