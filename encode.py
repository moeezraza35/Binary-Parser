from sys import stdout
import re

class Encode:
  def __init__(self, format:str, data:str):
    self.gap = len(format)
    self.data = b""
  
    cursorStart = 0
    cursorEnd = 0
    endOfFile = len(data)
    while(cursorEnd < endOfFile):
      cursorEnd = cursorStart + self.gap
      part = data[cursorStart:cursorEnd]
      if re.search(format.format(".."),part):
        # print(part.replace(" ", '.')) # Debug print
        # Exracting hex value from the part
        hexValue = re.findall(format.format("(..)") , part)[0]
        stdout.write(hexValue+' ')
        self.data += bytes.fromhex(hexValue)
      else:
        raise ValueError("Data format is invalid")
      cursorStart += self.gap