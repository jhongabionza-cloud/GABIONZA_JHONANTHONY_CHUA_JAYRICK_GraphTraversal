class Graph:
    def __init__(self, vertex_count):

        self.__V = vertex_count
        self.__adj = []

        for _ in range(self.__V):
            self.__adj.append([])

    def addEdge(self, u, v):
        
        self.__adj[u].append(v)
        self.__adj[v].append(u)

    def neighbors(self, u):
    
        return self.__adj[u]

    def printGraph(self):
        print("Adjacency List:")
        for u in range(self.__V):
            print(f"{u}: {self.neighbors(u)}")

    def dfsFrom(self, start):
        visited = [False] * self.__V
        print("Recursive DFS:", end=" ")
        self._dfsHelper(start, visited)
        print()

    def _dfsHelper(self, u, visited):
        visited[u] = True
        print(u, end=" ")

        for v in self.neighbors(u):
            if not visited[v]:
                self._dfsHelper(v, visited)

    def iterativeDFS(self, start):
        visited = [False] * self.__V
        stack = [start]

        print("Iterative DFS:", end=" ")
        while stack:
            u = stack.pop()

            if visited[u]:
                continue

            visited[u] = True
            print(u, end=" ")

            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)
        print()

    def bfs(self, start):
        visited = [False] * self.__V
        distance = [-1] * self.__V
        parent = [-1] * self.__V
        queue = [start]
        front = 0

        visited[start] = True
        distance[start] = 0

        print("BFS:", end=" ")
        while front < len(queue):
            u = queue[front]
            front += 1
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
        
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print()
        print("BFS distances:", distance)
        print("BFS parents:  ", parent)
        return distance, parent

    def countConnectedComponents(self):
        visited = [False] * self.__V
        component_count = 0

        for start in range(self.__V):
            if not visited[start]:
                component_count += 1
                stack = [start]
                visited[start] = True

                while stack:
                    u = stack.pop()
                    for v in self.neighbors(u):
                        if not visited[v]:
                            visited[v] = True
                            stack.append(v)

        return component_count

    def isBipartite(self):
        color = [-1] * self.__V

        for start in range(self.__V):
            if color[start] == -1:
                color[start] = 0
                queue = [start]
                front = 0

                while front < len(queue):
                    u = queue[front]
                    front += 1

                    for v in self.neighbors(u):
                        if color[v] == -1:
                            color[v] = 1 - color[u]
                            queue.append(v)
                        elif color[v] == color[u]:
                            return False

        return True


def main():

    VERTEX_COUNT = 6
    EDGES = [
        (0, 1),
        (0, 2),
        (1, 3),
        (1, 4),
        (2, 4),
        (3, 5),
        (4, 5)
    ]

    graph = Graph(VERTEX_COUNT)

    for u, v in EDGES:
        graph.addEdge(u, v)

    print("PART 2: BUILD THE GRAPH")
    graph.printGraph()
    print()

    print("PART 3: RECURSIVE DFS")
    graph.dfsFrom(0)
    print()

    print("PART 4: ITERATIVE DFS")
    graph.iterativeDFS(0)
    print()

    print("PART 5: BFS")
    graph.bfs(0)
    print()

    print("ADDITIONAL GRAPH CHECKS")
    print("Connected components:", graph.countConnectedComponents())
    print("Is the graph bipartite?", graph.isBipartite())


if __name__ == "__main__":
    main()
