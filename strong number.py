temp=num=int(input("Enter the number"))#451
out=0
while num!=0:
  ld=num%10
fact=1
while ld!=0:
     fact=fact*ld
    ld=ld-1
    out=out+fact
    num=num//10
if temp==out:
    print("strong number")
else:
    print("not strong number")


    
