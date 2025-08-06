tup=[1,2,3,4,5,6]
a=int(input("enter no"))
i=0
for elt in tup:
    if (a==elt):
        print("found",i,a)
    i+=1