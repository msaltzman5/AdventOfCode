# Part 1:
# Answer:
# Not: 

# Part 2: 
# Answer: 
# Not:

filePath = "input.txt"
filePath = "../sample_input.txt"

class Graph:
  def __init__(self, num_of_nodes):
    self.m_num_of_nodes = num_of_nodes

    # Initialize the adjacency matrix
    # Create a matrix with `num_of_nodes` rows and columns
    self.m_adj_matrix = [[0 for column in range(num_of_nodes)] 
                        for row in range(num_of_nodes)]

  def add_edge(self, node1, node2):
    self.m_adj_matrix[node1][node2] = 1

  def get(self, node1, node2):
    return self.m_adj_matrix[node1][node2]

  def print_adj_matrix(self):
    for row in self.m_adj_matrix:
      print(row)

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)
  # print(inputData)
  # for r in inputData:
  #   print(r)
  # print()

  grid_size = 10

  graph = Graph(grid_size)

  # graph.add_edge(0, 0)
  # graph.add_edge(0, 1)
  # graph.add_edge(0, 2)
  # graph.add_edge(1, 3)
  # graph.add_edge(1, 4)
  # graph.add_edge(4, 2)
  # graph.add_edge(4, 3)

  # graph.print_adj_matrix()

  for l in inputData:
    key, pairs = l.split("-")
    print(key, " ", pairs)
    for p in pairs.split(","):
      print(p)
      key_num = int(key)
      p_num = int(p)
      graph.add_edge(key_num, p_num)
      # if key_num < p_num:
      #   graph.add_edge(key_num, p_num)
      # else:
      #   graph.add_edge(p_num, key_num)

  graph.print_adj_matrix()

  count = 0

  counts = {i:0 for i in range(grid_size)}
  for i in range(grid_size):
    for j in range(grid_size):
      if graph.get(i,j) == 1 and graph.get(j,i) == 1:
        count += 1
      # if graph.get(i,j) == 1:
      #   count += 1
      # print(counts[i])
      counts[i] += graph.get(i,j)
      counts[i] += graph.get(j,i)

  print(count)

  sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

  print(sorted_counts)

  # print(sorted(counts.items(), key=lambda x: x[1], reverse=True)[0][0])

if __name__ == "__main__":
  main(filePath)
