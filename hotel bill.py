print("             ROYAL HOTEL")
print("="*40)
print("         MENU")
print("-"*30)
print("1.RICE.""\n2.PONGAL.""\n3.POORI.""\n4.IDLY.""\n5.DOSA.""\n6.PAROTTA.")
print("-"*30)
food={1:["RICE",90],2:["PONGAL",40],3:["POORI",15],4:["IDLY",10],5:["DOSA",40],6:["PAROTTA",20]}
add=[]
t=0
amt=0
while True:
    while True:
        while True:
            try:
                order=int(input("Order your food:"))
                break
            except ValueError:
                print("Enter only numbers")
            
        if order in food:
            for c,i in enumerate(add):
            
                if i[0]==food[order][0]:
                    print("food is already ordered")
                    q=int(input("Do you want additional quantity:"))
                    add[c][2]+=q
                    add[c][3]=add[c][2]*add[c][1]
                    break

            else:
                qty=int(input("Enter the quantity:"))
                o=(food[order][0])
                rate=food[order][1]
                tot=(food[order][1])*qty
                add.append([o,rate,qty,tot])

                print(f"Orderded food:{food[order][0]}")
                print(f"Food quantity:{qty}")
            
        else:
            print("food is not available")

        ch=input("Any other order:")

        if ch=="no":
            print("             ROYAL HOTEL")
            print("="*40)
            print("        BILL")
            print("-"*40)
            print("%-10s%6s%10s%7s"%("Itemname","Rate","Quantity","Total"))
            print("-"*40)

            # Reset t before calculating
            t=0

            for i in add:   
                print("%-10s%5d%7d%10d"%(i[0],i[1],i[2],i[3]))
                t+=i[3]

            amt=t

            print("-"*40)
            print(f"             Total           {t}")
            break

    choice=input("Any more orders:")
    
    if choice=="n":
        print(f"Total amount:{amt}")
        print("Thank you")
        break

