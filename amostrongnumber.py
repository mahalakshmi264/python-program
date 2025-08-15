temp1=temp=num=int (input("enter the value"))#123
count=0
while num!=0:
 ld=num%10
 count+=1
 num=num//10   #count create


out=0
while temp!=0:

  ld=temp%10
  out=out+ld**count     # 1+2+3 total count +  cupe
  temp=temp//10

  
  
      
if temp1==out:
    print("amstrong")
else:
        print("not amostrong")


