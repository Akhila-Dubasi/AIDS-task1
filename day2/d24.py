def billcal(n):
    if(n<=50):
        return n*3.80
    elif(n>50 and n<=100):
        return ((50*3.80)+((n-50)*4.20))
    elif(n>100 and n<=200):
        return ((50*3.80)+(50*4.20)+((n-100)*5.10))
    elif(n>200 and n<=300):
        return ((50*3.80)+(50*4.20)+(100*5.10)+((n-200)*6.30))
    else:
        return ((50*3.80)+(50*4.20)+(100*5.10)+(100*6.30)+((n-300)*7.50))
cno=input("Enter consumer number")
cname=input("Enter consumer name")
lr=int(input("Enter the lat month reading"))
cr=int(input("Enter the currentt month reading"))
print("consumer number",cno)
print("consumer name",cname)
k=abs(cr-lr)
print("current bill",billcal(k))

