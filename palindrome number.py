num=input("enter the string")#maha
out=''
for char in num:
    out= char+out
if num==out:
    print("palimdrome")
else:
    print("non palindrome")
