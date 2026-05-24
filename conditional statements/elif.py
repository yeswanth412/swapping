a=int(input("enter the entry time:"))
b=int(input("enter the exit time:"))
c=b-a
print("the total time taken is :",c)
d=100
if c<=2:
  print("the amount to be paid is",d)
elif c>=2 and c<=5:
  print("the amount to be paid is ",c*50)
elif c>=6 and c<=13:
  print("the amount to be paid is ",100+(c-2) *30)
elif c>=12 and c<=24:
  print("the fixed amount to be paid is ",d*5)
else c>24 and c<=48:
  print("the fixed amount to be paid is ",d*10)
