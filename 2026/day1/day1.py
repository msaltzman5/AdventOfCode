# Part 1:
# Answer: 11,420,235
# Not: 

# Part 2: 54875
# Answer:


filePath = "day1_input.txt"
# filePath = "../sample_input.txt"

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)
  # print(inputData)

  my_dict = dict({})
  for l in inputData:
    num = int(l)
    if num in my_dict:
      curr = my_dict[num]
      my_dict[num] = curr + 1
    else:
      my_dict[num] = 1

  # Part 1
  # new = sorted(my_dict.items(), key=lambda item: item[1], reverse=True)
  # Part 2
  new = sorted(my_dict.items(), key=lambda item: item[1])

  mult = 1
  for i in range(3):
    mult *= new[i][0]

  print(mult)

if __name__ == "__main__":
  main(filePath)