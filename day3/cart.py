def search(x,y):
    if y in x:
        print(y," is present in your cart")
    else:
        print(y," is not present in cart")
def remove(x,y):
    if y in x:
        x.remove(y)
    else:
        print("Element not found")
def display(x):
    print(x)
def count(x):
    print(len(x))
x=[]
while True:
    o=int(input("Enter your choice \n1.Add Product \n2.Remove Product \n3.Search Product \n4.Display the cart \n5.Number of items in cart \n6.Sort the cart \n7.Clear the cart \n8.Exit"))
    if o==1:
        x.append(input("Enter Item to be added"))
    elif o==2:
        remove(x,input("Enter Product to be removed"))
    elif o==3:
        search(x,input("Enter item to be searched"))
    elif o==4:
        display(x)
    elif o==5:
        print("Number of elemets in cart are",count(x))
    elif o==6:
        x.sort()
        print(x)
    elif o==7:
        x.clear()
    else:
        break


