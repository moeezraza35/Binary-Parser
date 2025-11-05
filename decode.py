from io import TextIOWrapper
from sys import stdout

class Decode:
  def __init__(self, format:str, data:bytes, output:TextIOWrapper):
    add_flag = False
    hexcode = ""
    hexdata = data.hex()
    for i in hexdata:
      hexcode += i
      if add_flag:
        block = format.format(hexcode)
        stdout.write(block)
        output.write(block)
        hexcode = ""
      add_flag = not add_flag
    output.close()