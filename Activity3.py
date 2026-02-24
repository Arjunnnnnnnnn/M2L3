#a=input("Enter any three digit number: ")
#dig3=a[-1]
#dig2=a[1]
'''dig1=a[0]
x=int(dig1)
y=int(dig2)
z=int(dig3)
v=int(a)
while (x**3)+(y**3)+(z**3)==v:
    print("It is armstrong number.")
    break
else:
    print("Not an armstrong number.")
'''
num=int(input("Enter a number: "))
sum=0
temp=num
while temp>0:
    digit=temp%10
    sum+=digit**3
    temp//=10
if num==sum:
    print("It is armstrong number.")
else:
    print("Not an armstrong number.")