# a=range(10)
# for elt in range(5,30):
#     print(elt)
# for elt in range(3,31,3):
#     print(elt)
# #wap to find sum of first n number
n=int(input("enter no."))
sum=0
i=0
for elt in range(n+1):
    sum+=i
    i+=1
    print(sum)