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
  # print(waypoints)

  pos = 0
  
  # Part 1
  # for i in range(len(instructions)):
  #   pos += 1
  #   while instructions[i] != waypoints[pos]:
  #     pos += 1
      
  # Part 2
  # Need to do something greedy, so I think we can just take the best move at any point?
  # r => rvbgyo ==> 654321
  # o => orvbgy
  # y => yorvbg
  # g => gyorvb
  # b => bgyorv
  # v => vbgyor
  idk = {
    'r': 'rvbgyo',
    'o': 'orvbgy',
    'y': 'yorvbg',
    'g': 'gyorvb',
    'b': 'bgyorv',
    'v': 'vbgyor',
  }


  new_instructions = []
  curr = 'r'

  i = 0
  while i < len(instructions):
    print(instructions[i])
    i += 1

  # print(pos)

if __name__ == "__main__":
  main(filePath)
