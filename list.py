#mylist=["prashatnt","ashish","komal","ankush","ashish",77,"sandip",60.52,"prashant"]
#print(mylist)
#print(type(mylist))
#print(mylist[0])
#print(mylist[1])
#print(mylist[-1])
#print(mylist[2:5])
#print(mylist[:5])
#print(mylist[1:])
#print(mylist[1:8:2])
#print(mylist[:])
#print(mylist[::-1])
#mylist[2]="Akshay"
#print(mylist)
#IN operator we use to check the values present in list or not
#print(mylist)
#if"ankush"in mylist:
 #   print("yes ankush is available")
#else:
 #  print("not available")
#if we have to represent stack,qoue,linklist with the help of list datatype is possible
#append function is used to add any object in ur list
#mylist.append("harsh")
#mylist.append("laxman")
#print(mylist)
#we can also insert we can add element at specified index (.insert)
#mylist.insert(1,"jyoti")
#print(mylist)
#(.remove)
#we can remove any element using this
#mylist.remove("sandip")
#print(mylist)
#newlist=mylist.copy() #cloning
#print(newlist)
#nested list
#mlist=[['prashant','jha'],['85.56'],[440022,"yyy"]]
#print("example of multidimensional list:")
#print(mlist)
#print(mlist[row][col])
#print(mlist[0][0])
#print(mlist[0][1])
#print(mlist[1][0])
#print(mlist[2][0])
#print(mlist[2][1])
#print(mlist[2])
#list1=["prashant","jha"]
#print(list1*2)
#list2=[13,42.50]
#print(list1+list2)
#list2=[50,25.50,'prashant']
#del list2[2]
#print(list2)
#del (list2)
#print(list2)
#v=[1,2,3,4,5]
#for i in v:
#    print(i)
#list3=['k','j','b']
#list3.clear()
#print(list3)
#name="Jyoti"
#print(name)
#myname=list(name)#typecasting=converting str into list
#print(myname) #["J","y","o","t","i"]
#mylist=[56,78,97,455]
#mylist.reverse()
#print(mylist)
#sortin example
#mylist=[56,8,987,455]
#mylist.sort()
#print(mylist)
#default sorting order for number is ascending order
#default sorting order for string is alphabetical order
#we should know that list should contain homogeneous data oterwise we will get type error
#pythin2 first short number then string follow
#mylist.sort(reverse=True)
#print(mylist)
mylist=[44,22,77,0,9,66]
newlist=mylist #both the list having same adderss
print(id(mylist))
print(id(newlist))