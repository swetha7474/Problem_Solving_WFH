cart = ["M 3", "J 1", "T 2"]
total = 0
if cart == [] or cart[0] == "" or cart == [None]:
   print(total)
else:    
    for i in range(0,len(cart)):
      item = cart[i].split(" ")
      name = item[0]
      qty = int(item[1])
      if name == "M":
        total = total + 500*qty
      elif name == "J":
        total = total + 3000*qty
      elif name == "T":
        total = total + 1500*qty
      elif name == "P":
        total = total + 10*qty
print(total)



