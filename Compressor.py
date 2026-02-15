from Huffmancode import frequency, encode
import sys

########################
inputFile="input.txt" ##
########################

try:
 with open(inputFile,"rt", encoding="utf-8") as file:

  text = file.read()
except Exception as e:
 print(e)
 if __name__ == "__main__":

  sys.exit(0)

if text == "":
 print("there is no string present")
 sys.exit(0)

freq_map = frequency(text)
bits = encode(freq_map,text)

import pickle

with open("compressed_output.bin","wb") as compressed:
 pickle.dump(freq_map, compressed) 
 compressed.write(bits)
