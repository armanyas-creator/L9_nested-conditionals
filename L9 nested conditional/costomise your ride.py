print("select your ride:  ")
ride=(int(input("1.bike\n2.car\nenter your choice: ")))
if ride==1:
    choice=(int(input("select your bike: \n1.activa\n2.bullet\nenter your choice: ")))
    if choice==1:
      print("you have selected activa")
    else:
        print("you have chosen bullet")
elif ride==2:
    choice1=(int(input("select your car\n1.BMW\n2.mercedes\nenter your choice:   ")))
    if choice1==1:
        print("you have selected BMW")
    else:
        print("you have selected mercedes")
else:
    print("invaled choice")