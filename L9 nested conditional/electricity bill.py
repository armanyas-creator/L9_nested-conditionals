units=
if units<=50:
    cost=units*2.60
    tax=25
    total=cost+tax
    print("total electricity bill is ",total)
elif units>50 and units<=100:
    cost=units*3.25
    tax=35
    total=cost+tax
    print("total electricity bill is ",total)
elif units>100 and units<=200:
    cost=units*5.25
    tax=45
    total=cost+tax
    print("total electricity bill is ",total)
elif units>200:
    cost=units*6.25
    tax=75
    total=cost+tax
    print("total electricity bill is ",total)
else:
    print("invalid input")