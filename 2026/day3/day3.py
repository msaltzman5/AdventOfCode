# Part 1:
# Answer: 355
# Not: 

# Part 2: 1573
# Answer:


filePath = "day3_input.txt"
# filePath = "../sample_input.txt"

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)
  # print(inputData)

  # for r in inputData:
  #   print(r)

  grid = inputData

  count = 0

  grid_len = len(grid[0])

  # Part 1
  # for s in range(1,grid_len):
  #   # print(s)
  #   for i in range(grid_len - s):
  #     for j  in range(grid_len - s):
  #       if grid[i][j] == '#' and grid[i+s][j] == '#' and grid[i][j+s] == '#' and grid[i+s][j+s] == '#':
  #         count +=1

  # Part 2
  for s in range(1,grid_len):
    for i in range(grid_len - s):
      for j  in range(grid_len - s):
        for r in range(s):
          if grid[i][j+r] == '#' and grid[i+s-r][j] == '#' and grid[i+r][j+s] == '#' and grid[i+s][j+s-r] == '#':
            count +=1

  print(count)

if __name__ == "__main__":
  main(filePath)
