m={"idli":40,"dosa":60,"vada":30,"tea":15}
print(m)
n=input("Name: ");i=input("Item: ").lower();q=int(input("Qty: "))
b=m[i]*q*95/100
print("Customer:",n,"| Item:",i,"| Qty:",q,"| Bill: Rs.",b)