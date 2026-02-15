

from Tree import *
def frequency (text,freq_map={'\0':0}):
 
 for x in text:
  if x in freq_map:
   value = freq_map.get(x)
   freq_map.update({ x : value + 1 })
  else:
   freq_map.update({ x : 1 })
 return freq_map
   
def encode(freq_map,text,Bits=[],PaddedByte="",Padding=0):
 
 Nodes = mapping(freq_map)
 
 HuffmanCodes = codes(Nodes)

 
 text = "".join(HuffmanCodes[c] for c in text)
 for i in range(0,len(text), 8):
   
   Byte = text[i:i + 8]
   if len(Byte) % 8 == 0:

    Bits.append(int(Byte,2))

   else:
        PaddedByte = Byte
        #print(PaddedByte)

        while len(PaddedByte) < 8:
         Padding += 1
         PaddedByte = PaddedByte + "0"
 
 try:
    Paddedbyte = int(PaddedByte,2)
    Bits.append(Paddedbyte)
    Bits.insert(0,Padding)
 except:
   Bits.insert(0,0)

 
 
 
 Bits = bytearray(Bits)
 return Bits

    