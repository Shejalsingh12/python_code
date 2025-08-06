tup=(1,4,9,16,25,36,49,64,81,100)
idx=0
x=int(input("enter no."))
while((idx<len(tup))):
    if(tup[idx]==x):
      print(idx,x)
    idx+=1