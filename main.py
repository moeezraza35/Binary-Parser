from decode import Decode
from encode import Encode
import argparse
import json

if __name__ == "__main__":
  parser = argparse.ArgumentParser(
    prog="Binary Parser",
    description="Export a text file with hexa-decimal code in any given file.",
    epilog="Use [-h] or [--help] for guide"
  )
  parser.add_argument("File", help="Enter file name to decode or encode back")
  parser.add_argument("-D", "--decode", action="store_true", help="Convert file to hexa-decimal code")
  parser.add_argument("-E", "--encode", action="store_true", help="Convert hexa-decimal code back to file")
  args = parser.parse_args()

  if args.decode == args.encode:
    raise KeyError("Selected options are invalid please use one of [-D/--decode] or [-E/--encode]")
  # Importing settings
  settings = {}
  with open("settings.json") as file:
    settings = json.loads(file.read())
    file.close()
  
  if args.decode:
    # Compiling the file
    file = open(args.File, "rb")
    Decode(settings["format"], file.read(), open(settings["output"], "wt"))
    file.close()
  
  else:
    file = open(args.File, "wb")
    dataFile = open(settings["output"], "rt")
    e = Encode(format=settings["format"], data=dataFile.read())
    dataFile.close()
    file.write(e.data)
    file.close()
