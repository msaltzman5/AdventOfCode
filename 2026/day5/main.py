# Part 1:
# Answer: 25131
# Not: 

# Part 2: 
# Answer: 40235559
# Not: 8,630,502 <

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
  # print(commands)

  # Part 1
  # seen = set()

  # def performAction(display, command):
  #   new_display = ''
  #   if len(command) == 1: # [x]
  #     if display == '0':
  #       new_display = command
  #     else:
  #       new_display = display + command
  #   elif len(command) == 2: # [*x] [/x]
  #     digits = int(display)
  #     op_digit = int(command[1])
  #     if command[0] == '*':
  #       new_display = str(digits * op_digit)
  #     elif command[0] == '/':
  #       new_display = str(digits // op_digit)
  #   elif len(command) == 3: # [oct]
  #     digits = int(display)
  #     new_display = oct(digits)[2:]
  #   elif len(command) == 4: # [bksp] [x->y]
  #     if command == 'bksp':
  #       remove = display[:-1]
  #       if remove == '':
  #         new_display = '0'
  #       else:
  #         new_display = display[:-1]
  #     else:
  #       new_display = display.replace(command[0], command[3])
  #   return new_display

  # for i in range(len(commands)):
  #   for j in range(len(commands)):
  #     for k in range(len(commands)):
  #       display1 = performAction('0', commands[i])
  #       display2 = performAction(display1, commands[j])
  #       display3 = performAction(display2, commands[k])
  #       num = int(display3)
  #       if num not in seen:
  #         seen.add(num)
  
  # print(sum(seen))

  # Part 2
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
    new_display = str(int(new_display))
    if len(new_display) > 4:
      new_display = display
    return new_display

  seen = {'0'}
  
  while True:
    found_new = False
    for display in list(seen):
      for c in commands:
        d = performAction(display, c)
        if d not in seen:
          seen.add(d)
          found_new = True
    if not found_new:
      break

  print(sum(int(s) for s in seen))


if __name__ == "__main__":
  main(filePath)
