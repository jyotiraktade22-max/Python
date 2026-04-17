#myset={1,2,"sanjay",5.66,"kajal","jyoti","bhagya"}#set doesn't store the data orderwise
#print(myset)
#print(type(myset))
#print(myset[0])#if we accesss the ements from set usin index it shows error
#myset.add(60)
#print(myset)
#myset.discard(3)
#print(myset)
#myset.remove(3)
#print(myset)
#myset={10,20,30,40}
#yorset={"Jyoti","Raktade"}
#newset=myset.union(yorset)
#print(newset)
#myset={10,20,30,40}
#yorset={10,50,60,30}
#print(myset.intersection(yorset))#it checks the first set elements with second set in this case it will show 20 40 ans not along with 50 60
#print(myset.difference(yorset))
#myset={10,20,30,40}
#print(myset.pop())
#print(myset.clear())
#wap to accept three numbers like a,b,c no find max number
#a=int(input("Enter the value of a:"))
#b=int(input("Enter the value of b:"))
#c=int(input("Enter the value of c:"))

#if a>b:
 #  if a>c:
 #   print("a is greater")
 #  else:
#    print("c is graeter")
#else:
#  if b>c:
#    print("b is graeter")
#  else:
 #   print("c is grater")


#wap to accept three numbers like a,b,c no find min number
#a=int(input("Enter the value of a:"))
#b=int(input("Enter the value of b:"))
#c=int(input("Enter the value of c:"))

#if a<b:
#   if a<c:
#    print("a is smaller")
#   else:
#     print("c is smaller")
#else:
#  if b<c:
#    print("b is smaller")
#  else:
#    print("c is smaller")
#for(initialization:condition:inc/dec)
#for i in range(5):
#    print(i)
#for i in range(5):
#    print(i)
#for i in range(1,11,2):
#     print(i)
#for i in range(1,11):
    #print(i*2," ",i*3,"",i*4,"",i*5,"",i*6,"",i*7,"",i*8,"",i*9,"",i*10,"")
#username=input("enter the Username:")
#password=input("Enter the password:")
#if username==password:
#    print("login successful")
#else:
#    print("Invalid login")
#brand=input("Enter your coldrink name either in upper case or in lower case but not combine ")
#if brand=="pepsi" or brand=="PEPSI":
#    print("swag")
#elif brand=="dew" or brand== "DEW":
#    print("dar ke age jeet hai")
#elif brand=="thumsup" or brand== "THUMSUP":
#    print("Taste the thunder")
#else:
#    print("Go with ur brand")
#n1=int(input("Enter the first number"))
#n2=int(input("Enter the second number"))
#n3=int(input("Enter the third number"))
#if n1>n2 and n1>n3:
#    print("Biggest Nuber is:",n1)
#elif n2>n3:
#    print("Biggest Nuber is:",n2)
#else:
#     print("Biggest Nuber is:",n3)
count=0
for i in range(9):
    if i%2==0:
        print(i)
    else:
        print(i)
        count+=1
print("count=",count)
