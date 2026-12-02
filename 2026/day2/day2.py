# Part 1:
# Answer:
# Not: 1692 (too low)

# Part 2: 
# Answer:


filePath = "day2_input.txt"
# filePath = "../sample_input.txt"

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)[0]
  # print(inputData)
  instructions = inputData

  waypoints = 'roygbv' * 100
  # print(waypoints)

  # pos = waypoints[0]

  # next_instr = instructions[0]
  travel = 0
  pos = 0

  for i in range(len(instructions)):
    if i > 0 and  instructions[i] == instructions[i-1]:
      pos += 6
    while pos < len(waypoints) and instructions[i] != waypoints[pos]:
      # print(instructions[i])
      # print(waypoints[pos])
      # print()
      # # travel += 1
      pos += 1
    # print(pos, "\n")
  
  print(pos)

if __name__ == "__main__":
  main(filePath)