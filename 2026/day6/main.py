# Part 1:
# Answer:
# Not: 

# Part 2: 
# Answer: 
# Not:

filePath = "input.txt"
filePath = "sample_input.txt"

# https://bradfieldcs.com/algos/graphs/representing-a-graph/
# class Vertex(object):
#     def __init__(self, key):
#         self.key = key
#         self.neighbors = {}

#     def add_neighbor(self, neighbor, weight=0):
#         self.neighbors[neighbor] = weight

#     def __str__(self):
#         return '{} neighbors: {}'.format(
#             self.key,
#             [x.key for x in self.neighbors]
#         )

#     def get_connections(self):
#         return self.neighbors.keys()

#     def get_weight(self, neighbor):
#         return self.neighbors[neighbor]

# class Graph(object):
#     def __init__(self):
#         self.verticies = {}

#     def add_vertex(self, vertex):
#         self.verticies[vertex.key] = vertex

#     def get_vertex(self, key):
#         try:
#             return self.verticies[key]
#         except KeyError:
#             return None

#     def __contains__(self, key):
#         return key in self.verticies

#     def add_edge(self, from_key, to_key, weight=0):
#         if from_key not in self.verticies:
#             self.add_vertex(Vertex(from_key))
#         if to_key not in self.verticies:
#             self.add_vertex(Vertex(to_key))
#         self.verticies[from_key].add_neighbor(self.verticies[to_key], weight)

#     def get_vertices(self):
#         return self.verticies.keys()

#     def __iter__(self):
#         return iter(self.verticies.values())

#     def bfs_distances(self, start):
#         from collections import deque

#         # if start not in self.adj:
#         #     return {}
        
#         if self.get_vertex(start) is None:
#             return {}

#         # Dictionary to store the shortest distance from `start` to each visited node
#         # This also acts as our `visited` set
#         distances = {start: 0}
#         queue = deque([start])
#         print(queue)

#         while queue:
#             current = queue.popleft()

#             # for neighbor in self.adj[current]:
#             #     if neighbor not in distances:
#             #         distances[neighbor] = distances[current] + 1
#             #         queue.append(neighbor)
#             # print(self.get_vertex(current).get_connections())

#             for neighbor in self.get_vertex(current).get_connections():
#                 print(neighbor)
#                 if neighbor not in distances:
#                     distances[neighbor] = distances[current] + 1
#                     queue.append(neighbor)

#         return distances

class Graph:
    def __init__(self, directed=False):
        # Adjacency list mapping each node to a list of its neighbors
        self.adj = {}
        self.directed = directed

    def add_edge(self, u, v):
        # Ensure both nodes exist in the dictionary
        if u not in self.adj:
            self.adj[u] = []
        if v not in self.adj:
            self.adj[v] = []

        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)
    
    def get_corners(self):
        corners = []
        for k,v in self.adj.items():
            if len(v) == 4:
                corners.append(k)
        return corners

    def __str__(self):
        p = ''
        for k,v in self.adj.items():
            p = p + str(k) + ' ' + str(v) + '\n'
        return p

    def bfs_distances(self, start):
        from collections import deque

        if start not in self.adj:
            return {}

        # Dictionary to store the shortest distance from `start` to each visited node
        # This also acts as our `visited` set
        distances = {start: 0}
        queue = deque([start])

        while queue:
            current = queue.popleft()

            for neighbor in self.adj[current]:
                if neighbor not in distances:
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)

        return distances

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)
  # print(inputData)
  # for r in inputData:
  #   print(r)
  # print()

  g = Graph()

  # g.add_edge(0, 1)
  # g.add_edge(0, 5)
  # g.add_edge(1, 2)
  # g.add_edge(2, 3)
  # g.add_edge(3, 4)
  # g.add_edge(3, 5)
  # g.add_edge(4, 0)
  # g.add_edge(5, 4)
  # g.add_edge(5, 2)

  # for v in g:
  #   for w in v.get_connections():
  #     print('{} -> {}'.format(v.key, w.key))

  for l in inputData:
    key, pairs = l.split("-")
    # print(key, " ", pairs)
    for p in pairs.split(","):
    #   print(p)
    #   key_num = int(key)
    #   p_num = int(p)
    #   g.add_edge(key_num, p_num)
      g.add_edge(key, p)
      g.add_edge(p, key)

  print(g)

#   for v in g:
#     for w in v.get_connections():
#       print('{} -> {}'.format(v.key, w.key))
  
#   print(g.get_vertices())

  print()
#   print(g.bfs_distances('4'))
#   print(g.bfs_distances('2'))
#   print(g.bfs_distances('3'))
#   print(g.bfs_distances('7'))

  print(g.get_corners())
  print()

  for c in g.get_corners():
    print(g.bfs_distances(c))


if __name__ == "__main__":
  main(filePath)
