#read a group of int values from the keyword as cmd line arguments and print sum
from sys import argv
argv=argv[1:]
sum=0
for x in argv:
    n=int(x)
    sum+=n
    print("the sum:",sum)

          
