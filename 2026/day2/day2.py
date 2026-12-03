# Part 1:
# Answer: 3665
# Not: 1692 (too low)

# Part 2: 
# Answer:


# filePath = "day2_input.txt"
filePath = "../sample_input.txt"

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)[0]
  # print(inputData)
  instructions = inputData

  waypoints = 'roygbv' * 1000

  pos = 0
  
  for i in range(len(instructions)):
    pos += 1
    while instructions[i] != waypoints[pos]:
      pos += 1
      
  print(pos)

if __name__ == "__main__":
  main(filePath)
