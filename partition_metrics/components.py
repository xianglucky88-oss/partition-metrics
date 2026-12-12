def components(nodes, edges):
    parent = {node: node for node in nodes}
    size = dict.fromkeys(nodes, 1)

    def find(node):
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    for a, b in edges:
        x, y = find(a), find(b)
        if x == y:
            continue
        if size[x] < size[y]:
            x, y = y, x
        parent[y] = x
        size[x] += size[y]
    return {node: find(node) for node in nodes}
