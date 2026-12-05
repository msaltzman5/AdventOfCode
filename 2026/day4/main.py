# Part 1:
# Answer: 
# Not: 

# Part 2: 
# Answer:


filePath = "input.txt"
# filePath = "../sample_input.txt"

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    # return file.read().strip().splitlines()
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)
  # print(inputData)
  barcodes = ''
  for r in inputData:
    barcodes += r
  print()
  # barcodes = inputData
  print(barcodes)

  count = 0
  
  # Part 1
  # for b in barcodes:
  #   for k in range(1, len(b) + 1):
  #     valid = True
  #     for i in range(len(b)):
  #       for j in range(i + k, len(b), k):
  #         if b[i] != '?' and b[j] != '?' and b[i] != b[j]:
  #           valid = False
  #           break
  #       if not valid:
  #         break
  #     if valid:
  #       count += k
  #       break
  # print(count)


  # Part 2
  for k in range(1, len(barcodes) + 1):
    valid = True
    for i in range(len(barcodes)):
      for j in range(i + k, len(barcodes), k):
        if barcodes[i] != '?' and barcodes[j] != '?' and barcodes[i] != barcodes[j]:
          valid = False
          break
      if not valid:
        break
    if valid:
      print(k)
      break

if __name__ == "__main__":
  main(filePath)
