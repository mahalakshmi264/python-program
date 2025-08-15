name=input("enter the name")#computer

vowels=''
consonent=''

for char in name:
    if  char in 'aeiou':
       vowels=vowels+char
       
       
    else:
           consonent+=char
           
           
print("vowels:",vowels)
print("consonent:",consonent)

