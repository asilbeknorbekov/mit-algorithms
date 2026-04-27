initial_deposit=int(input("Enter initial deposit: "))
payment_down=200000
low=0
high=1.0
r=(low +high)/2
count=0
while True:
    count+=1
    final_amount=initial_deposit*(1+(r/12))**36
    d=final_amount-payment_down
    if abs(d)<=100:
        print("Steps= ",count)
        print(r)
        break
    if d<0:
        low=r
    else:
        high=r
    r=(high+low)/2
    
    
