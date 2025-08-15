List=eval(input("enter the list")) #[10,20,30,50]
out=List[0]
for item in List:
    if out<item:
        out=item
   
print(out)
