# Part 1:
# Answer: 
# Not: 

# Part 2: 
# Answer:


# filePath = "input.txt"
filePath = "../sample_input.txt"

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)
  # print(inputData)
  for r in inputData:
    print(r)
  barcodes = inputData

  count = 0
    

  for b in barcodes:
    my_set = set(b)
    if len(my_set) == 1 and '?' in my_set:
      count += 1
      continue
    arr = []
    for c in b:
      arr.append(c)
      # for 


  print(count)


if __name__ == "__main__":
  main(filePath)
