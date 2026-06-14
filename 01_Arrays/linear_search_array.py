#Search for an element in an array (linear search).

def sequentialsearch(items,value):
    length=len(items)
    for i in range(int(length)):
        if items[i]==value:
            return i
    return -1

items=list()
num=int(input("Enter no. of element in list:"))

for i in range(0,num):
    n=int(input("Enter an element:"))
    items.append(n)

choice='y'
while choice=='y':
    s=int(input("Enter a number to be searched:"))
    i=sequentialsearch(items,s)
    if i==-1:
        print("value not found.")
    else:
        print("value found at position {}".format(i))
        choice=input("do you want to continue? n/y ")
