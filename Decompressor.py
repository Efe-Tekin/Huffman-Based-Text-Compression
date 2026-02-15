import pickle
from Tree import mapping

with open ("compressed_output.bin","rb") as decompress:
  freq_map = pickle.load(decompress)
  temp = decompress.read()


temp = list(temp)
header = temp.pop(0)
Bits = "".join(format(byte, '08b') for byte in temp)

if header > 0:
  Bits = Bits[:-header]

Root = mapping(freq_map)

Node = Root

DecodedText=[]
for Bit in Bits:
  
    if Bit== "1":
     Node = Node.right
    elif Bit== "0":
     Node = Node.left
    if Node.char is not None:
     DecodedText.append(Node.char)
     Node = Root

DecodedText="".join(DecodedText)

with open("decompressed_output.txt","wt", encoding="utf-8") as decompressed:
  decompressed.write(DecodedText)

import os
text=None
try:
  from Compressor import text, inputFile
  original_size = os.path.getsize(inputFile)
  print("original size",original_size,"bytes")
except Exception as e:
  print(e)
  pass

compressed_size = os.path.getsize("compressed_output.bin")
print("compressed size",compressed_size,"bytes")


if text == DecodedText:
  print("decompressed text and the original text are same")
elif text == None:
  print("cannot compare with the original file because the original file doesnt exist")
else:
  print("task completed unsuccessfully")

  

