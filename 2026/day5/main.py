# Part 1:
# Answer: 
# Not: 

# Part 2: 
# Answer:

import re

filePath = "input.txt"
# filePath = "../sample_input.txt"

def parseData(filePath: str) -> list[str]:
  with open(filePath, encoding='utf-8') as file:
    return file.read().strip().splitlines()

def main(filePath: str) -> None:
  inputData = parseData(filePath)
  # print(inputData)
  # for r in inputData:
  #   print(r)
  # print()

  commands = inputData[0].replace('[', '').replace(']', '').split(' ')
  print(commands)

  seen = set()

  def performAction(display, command):
    new_display = ''
    if len(command) == 1: # [x]
      if display == '0':
        new_display = command
      else:
        new_display = display + command
    elif len(command) == 2: # [*x] [/x]
      digits = int(display)
      op_digit = int(command[1])
      if command[0] == '*':
        new_display = str(digits * op_digit)
      elif command[0] == '/':
        new_display = str(digits // op_digit)
    elif len(command) == 3: # [oct]
      digits = int(display)
      new_display = oct(digits)[2:]
    elif len(command) == 4: # [bksp] [x->y]
      if command == 'bksp':
        remove = display[:-1]
        if remove == '':
          new_display = '0'
        else:
          new_display = display[:-1]
      else:
        new_display = display.replace(command[0], command[3])
    return new_display

  display = ''
  for i in range(len(commands)):
    for j in range(len(commands)):
      for k in range(len(commands)):
        # print('i: ', i)
        # print('j: ', j)
        # print('k: ', k)
        display1 = performAction('0', commands[i])
        # print('after display1 ' + display1)
        display2 = performAction(display1, commands[j])
        # print('after display2 ' + display2)
        display3 = performAction(display2, commands[k])
        # print('after display3 ' + display3)
        num = int(display3)
        if num not in seen:
          seen.add(num)
  
  # print(performAction('16', '/7'))

  print(sum(seen))

  

if __name__ == "__main__":
  main(filePath)
