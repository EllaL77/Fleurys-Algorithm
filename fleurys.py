sample_graph = {
    "A": ["B", "C"],
    "B": ["A", "C", "D", "E"],
    "C": ["A", "B"],
    "D": ["B", "E"],
    "E": ["B", "D"]
}

from collections import deque


def DFS(G, v):
    E = {v}
    stack = deque()
    stack.append(v)
    while stack:
        node = stack.pop()
        for w in G[node]:
            if w not in E:
                E.add(w)
                stack.append(w)
    return E


from copy import deepcopy


def bridge(G, v, next):
    global new_G
    new_G = deepcopy(G)
    new_G[v].remove(next)
    new_G[next].remove(v)
    reachable = DFS(G, v)
    new_reachable = DFS(new_G, v)
    if len(reachable) > len(new_reachable):
        new_G = deepcopy(G)
        return True
    else:
        return False


def start(G):
    # odd = 0
    s = list(G.keys())[0]
    for k, v in G.items():
        if len(v) % 2 == 1:
            # odd += 1
            s = k
    return s


def fleury(G):
    '''takes in an undirected eulerian graph G
    returns an eulerian circuit'''
    steps = [] # steps = [(checked_edge, is_bridge, is_removed)]
    path = []
    v = start(G)
    while any(G.values()):
        removed = False
        # check for bridge edge
        for node in G[v]:
            if bridge(G, v, node):
                steps.append(((node, v), True, False))
                continue
            else:
                steps.append(((node, v), False, True))
                G = deepcopy(new_G)
                removed = True
                break
        if removed == False:
            node = G[v][0]
            G[v].remove(node)
            G[node].remove(v)
            steps.append(((node, v), True, True))
        path.append(node)
        v = node
        steps.append("breaker")
    return steps

print(fleury(sample_graph))
