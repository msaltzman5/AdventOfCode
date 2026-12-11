# Part 1:
# Answer: 1480
# Not: 

# Part 2: 
# Answer: 
# Not:

filePath = "input.txt"
# filePath = "../sample_input.txt"

class Graph:
    def __init__(self, directed=False):
      # Adjacency list mapping each node to a list of its neighbors
      self.adj = {}
      self.directed = directed
      self.size = 0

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
        if len(v) == 2:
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

      return list(distances.items())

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

  for l in inputData:
    key, pairs = l.split("-")
    for p in pairs.split(","):
      g.add_edge(key, p)

  corners = g.get_corners()

  corners_bfs = []

  for c in corners:
    distances = g.bfs_distances(c)
    corners_bfs.append(distances)

  size = corners_bfs[0][len(corners_bfs[0])-1][1]
  center_depth = size / 2

  s = [] 

  for i in range(len(corners_bfs)):
    for j in range(len(corners_bfs[0])):
      if corners_bfs[i][j][1] == center_depth:
        s.append(corners_bfs[i][j][0])


  def most_frequent(List):
    return max(set(List), key=List.count)

  print(most_frequent(s))
  
if __name__ == "__main__":
  main(filePath)
