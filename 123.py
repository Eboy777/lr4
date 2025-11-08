class Graph:
    def __init__(self):
        self.nodes = {}

    def add_node(self, value, weight=1):
        if value not in self.nodes:
            self.nodes[value] = {'weight': weight, 'edges': []}

    def add_edge(self, from_node, to_node):
        if from_node in self.nodes and to_node in self.nodes:
            self.nodes[from_node]['edges'].append(to_node)

graph = Graph()
graph.add_node('A', 10)
graph.add_node('B', 2)
graph.add_node('C', 3)
graph.add_node('D', 4)
graph.add_node('E', 5)
graph.add_node('F', 6)
graph.add_node('G', 7)
graph.add_node('H', 8)
graph.add_node('K', 9)

graph.add_edge("A", "B")
graph.add_edge("A", "C")
graph.add_edge("A", "G")
graph.add_edge("B", "D")
graph.add_edge("C", "D")
graph.add_edge("D", "E")
graph.add_edge("D", "F")
graph.add_edge("G", "H")
graph.add_edge("G", "K")


def bfs(graph, start, target_weight):
    visited = []
    queue = [start]

    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)


            if graph.nodes[node]['weight'] == target_weight:
                return visited


            for neighbor in graph.nodes[node]['edges']:
                if neighbor not in visited:
                    queue.append(neighbor)

    return visited


def dfs(graph, start, target_weight):
    visited = []
    stack = [start]

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.append(node)


            if graph.nodes[node]['weight'] == target_weight:
                return visited


            for neighbor in reversed(graph.nodes[node]['edges']):
                if neighbor not in visited:
                    stack.append(neighbor)

    return visited

print(bfs(graph, 'A', 5))
print(dfs(graph, 'A', 5))
