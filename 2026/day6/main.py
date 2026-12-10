# Part 1:
# Answer: 25131
# Not: 

# Part 2: 
# Answer: 40235559
# Not: 8,630,502 <

import re

# filePath = "input.txt"
filePath = "../sample_input.txt"

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)
  # print(inputData)
  # for r in inputData:
  #   print(r)
  # print()



if __name__ == "__main__":
  main(filePath)
