# # # ("mypython")
# # # file = "hello, world!"

# # # print(file)

# # # x=7
# # # y=6
# # # prap= x * y
# # # print(prap)
# # # print(x)

# # # x=6
# # # y="john"

# # # print(y)

# # # # mi aaj comments shikli 
# # # number = 23

# # # print(number)

# # # age = ("i am 23 , year old")

# # # print (age)

# # # tree = ("tulsi","mango","papaya")
# # # (x,y,z) = tree 

# # # # print(y)
# # # print(tree)

# # # x=8
# # # y=8
# # # prap= x + y
# # # print(prap)
# # # print(y)

# # # x,y,z = 18 , 16 ,13
# # # print(x)
# # # print(y)
# # # print(z)

# # # a, b, c = (10,20,30)
# # # prap10, prap20, prap30 = "abc"

# # # print (a,b,c)
# # # print(prap10,prap20,prap30)

# # # creating a tuple
# # # tuple slicing
# # # nums=(1,2,3,4,5,6)
# # # print(nums[1:5])

# # # nums=(1,2,3,4,5,6)
# # # print(nums[-2])
# # # list comprehension
# # # numbers=[i for i in range(10)]
# # # print(numbers)

# # # filtering(only_red):
# # # colors= ["red","blue","green"]
# # # red_only=[i for i in colors if i=="red"]
# # # print(red_only)

# # # joining using list:
# # # list1=[1,2]
# # # list2=[3,4]
# # # list3=list1+list2
# # # print(list3)

# # # appending "yellow" to color
# # # colors=["red","green"]
# # # colors.append("yellow")
# # # print(colors)

# # # clearing
# # # data=[1,2,3,4,5]
# # # data.clear()

# # # sort
# # # prices=[10,5,20]
# # # prices.sort()
# # # print(prices)

# # # reversing a list
# # # my_list=["a","b","c"]
# # # my_list.reverse()
# # # print(my_list)

# # # index of occurance of "apple"
# # list=("apple","banana","mango") #run a loop and find apple position
# # list.index("apple")
# # print(list)

# # # function to find total number of item in a list:
# # # list=[1,2,3,4,5,6,7,8,9,10]
# # # list=(len(list))
# # # print(list)

# # # filtering by lenght
# # # words=["apple","banana","kiwi","strawberry"]
# # # words=[i for i in words if len(i)>5]
# # # print(words)

# # # descending order
# # # scores=[45,88,72,91]
# # # scores.sort(reverse=0)
# # # print(scores)

# # # why list2=list1 is not safe
# # # list1=[1,2,3]
# # # list2=list1
# # # list2.append(4)
# # # print(list1)

# # # sliceing:
# # # list=[1,2,3,4,5,6]
# # # list2=(list[:3])
# # # print(list2)

# # # append , extend
# # # list1=[1,2]
# # # list2=[3,4]
# # # list1.append(list2)
# # # print(list1)
# # # list1.extend(list2)
# # # print(list1)

# # # remove"cherry
# # fruits=["apple","cherry","banana","cherry"]
# # fruits.remove("cherry")
# # print(fruits)

# # # append/insert
# # # list=[1,2,3,4,5,6]
# # # list.insert(0,0)
# # # print(list)

# # # pop last element
# # # fruits=["apple","banana","cherry"]
# # # fruits2=fruits.pop()
# # # print(fruits)

# # # referance trap
# # # a=[1,2,3]
# # # b=a
# # # b.append(4)
# # # print(a)

# # # in-place vs new list
# # # list=[3,4,5,2,1]
# # # list.sort()
# # # print(list)
# # # list=[5,8,7,6]
# # # new_list=sorted(list)
# # # print(new_list)

# # # list method chaining 
# # # my_list=[1,3,4,2].sort()
# # # print(my_list)

# # # copying nested list
# # # list_a=[[1],[2]]
# # # list_b=list_a.copy()
# # # list_b[0][0]=99
# # # print(list_a)

# # # mathematical transformation
# # # range(1,21)
# # # range=[j for j in range(1,21)if j%3==0 and j%5==0]
# # # print(range)

# # # tuple
# # # list comprehension
# # # numbers=[j for j in range(10)]
# # # print(numbers)

# # # tuple list brackets
# # # tuple=(1,2,3)
# # # list=[1,2,3,]

# # # one item tuple
# # # my_fruit=("apple",)

# # # add "orange"
# # # fruits=["apple","banana"]
# # # fruits.append("orange")
# # # print(fruits)

# # # join two list
# # # list1=[10,20]
# # # list2=[30.40]
# # # list3=list1+list2
# # # print(list3)

# # # function to find lenght
# # # len(list or tuple)

# # # count
# # # numbers=(1,2,2,3,2)
# # # numbers.count(2)
# # # print(numbers)

# # # 8.list comprehension
# # # fruits=["apple","banana","cherry"]
# # # answer=[i for i in fruits if i !="apple"]
# #  print(answer)

# # 10.sort a list
# # nums=[5,2,8,1]
# # nums.sort()
# # print(nums)

# # 11.negative indexing
# # colors=("red","green","blue","yellow")
# # answer=(colors[-1])
# # print(answer)

# # 12.tuple slicing
# # my_tuple=[10,20,30,40,50,60]
# # answer=(my_tuple[2:5])
# # print(answer)

# # 13. updating a tuple
# # fruits=("apple","banana","cherry")
# # answer=list(fruits)
# # answer[1]="kiwi"
# # fruits=tuple(answer)
# # print(answer)

# # 15.filtering comprehension
# # result=[j for j in range(20) if j % 2==0]
# # print(result)

# # 16.tuple multyplying
# # nums=("a","b")*2
# # print(nums)

# # 17.check if "mango" exist in tuple 
# # fruit_bascket=("apple","banana","mango")
# # if "mango" in fruit_bascket:
# #     print("mango is there !")

# # 18.sort list in decending order
# # prices=[100,50,200]
# # prices.sort(reverse=True)
# # print(prices)

# # 19.clear vs del
# # my_list.clear()=empties the list but list is exists 
# # del my_list= delete the list no exists

# # 20. use tuple constructor
# # animals=["cat","dog"]
# # pets=tuple(animals)
# # print(pets)

# # 21 unpacking tuple
# # my_tuple=("red","green","blue")
# # (r,g,y)=my_tuple
# # print(r)
# # print(g)
# # print(y)

# # 22 asterisk unpacking
# # values=(1,2,4,5,6)
# # a,*b,c= values
# # print(a)
# # print(b)
# # print(c)

# # 23 shallow copy ,nested list
# # list_a=[1,2,[3,4]]
# # list_b=list_a.copy()
# # list_b[2][0]=99
# # print(list_a)
# # both list share the inner list

# # 24.
# # 25.even/odd
# # numbers=[1,2,3,4]
# # result=["even" if n%2==0 else "odd" for n in numbers]
# # print(result)

# # # 27 asterisk
# # fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
# # first,*tropical,last=fruits
# # print(first)
# # print(tropical)
# # print(last)

# # 28.method chaining
# # result=[3,1,2].sort()
# # print(result)
# # # correct=
# # nums=[3,1,2]
# # nums.sort()
# # print(nums)

# # seta & frozensets
# # 1. definition = curly brackets{}

# # 2.uniqueness
# # my_set={1,2,2,3,3,3}
# # print(my_set)

# # 3. both have the same value {true,1}becomes true

# # 4.which mwthod use single item in set
# # my_set.add(6)

# # 5.membership check
# # fruits={"apple","banana","cherry"}
# # if "banana" in fruits:
# #     print( )

# # 6.length of a set
# # student_data={1,2,3,4,5,6,7,8,9,10}
# # result=len(student_data)
# # print(result)

# # 7.unorderd nature
# # no we can not access a set atom using an index because set are unordered collections
# # they do not maintain any index or position

# # 8.the clear method 
# # the clear method removes all elements from the set
# # s={1,2,3}
# # s.clear()
# # print(s)

# # 9.data type in set
# # yes set can store mixed data types 
# # my_set={"apple",10,true}

# # 10.removing itoms
# # remove()= error
# # discard()= no error

# # 11.union operation 
# # s1={1,2,3}
# # s2={3,4,5}
# # s3=s1.union(s2)
# # print(s3)

# #12.intersection using & operator
# # set_a={1,2,3,4}
# # set_b={3,4,5,6}
# # result= set_a & set_b
# # print(result)

# # 13. difference
# # set1={"apple","banana","cherry"}
# # set2={"google","apple"}
# # set3=set1-set2
# # print(set3)

# # 14.symmetric difference 
# # the symmetric difference operator ^ returns element that are in either set but not in both
# # a={1,2,3}
# # b={3,4,5}
# # c=(a^b)
# # print(c)

# # 15.random removal(.pop())
# # my_set.pop()
# # the removed atom is random
# # sets are unordered so we cannot know which element will be poped

# # 16.updating sets
# # set1.intersection(set2) and set1.intersection_update(set2)?
# # intersection()= returns a new set,orignal sets remain unchanged
# # intersection_update= modifies set1 directly,keeps only common elements
# # set1={1,2,3}
# # set2={2,3,4}
# # # set3=set1.intersection(set2)
# # # print(set3)
# # set1.intersection_update(set2)
# # print(set1)

# # 17.looping through a set
# # colors={"red","blue","green"}
# # for color in colors:
# #     print(colors)

# # 18.joining multiple sets
# # using the union operators(|):
# # set1={1,2}
# # set2={3,4}
# # set3={5,6}
# # new_set= set1 | set2 | set3
# # print(new_set)

# # 19.mixing type=yes it works
# # a={1,2,3}
# # b={13,4,5}
# # c= a.union(b)
# # print(c)

# # 20. deletion 
# # my_set.clear()=removes all elements from the set
# # set exicute but becomes empty
# # del my_set= delete the all set and returns error

# # 21. symmetric difference update
# # a={1,2,3}
# # b={3,4,5}
# # a.symmetric_difference_update(b)
# # print(a) a is modified in place

# # 22.frozenset basics
# # frozenset is an immutable
# # fs=frozenset([1,2,3])
# # print(fs)

# # 23.subset logic
# # set_a={1,2,3}
# # set_b={1,2,3}
# # set_a.issubset(set_b)
# # print(set_a)

# # 24.disjoint sets
# # set1={1,2,3}
# # set2={3,4,5}
# # set1.isdisjoint(set2)
# # print(set1)

# # 25.boolean/integer conflict
# # my_set={0,False,"apple"}
# # result=len(my_set)
# # print(result) o and false as thr same

# # 26. frozenset operations
# # a={1,2}
# # fs= frozenset[2,3]
# # result=a.union(fs)
# # type=type(result)
# # print(type)
# # yes we can perfrom union between set and frozenset

# # 27.memory & performance (remove duplicates)
# # my_list=[1,2,2,3,3,4]
# # my_list2=list(set(my_list))
# # print(my_list2)

# # 29. complex difference 
# # A={1,2,3}
# # B={4,5,6}
# # C={7,8,9}
# # result= A.difference(B,C)
# # print(result)

# # 30.immutability error
# # fs=frozenset([1,2,3])
# #  result=fs.add(4)
# #  print(result)
# #  add,remove,clear do not exist
# # result=fs.union({4})
# # print(result)

# # if statrments & logical operators

# # 1.bsic if statement
# # a=2
# # b=2
# # if a == b:
# #     print("a is equal to b")

# # 2.=vs==operator
# # = assigns a value to variable
# # == check if two values are equal
# # a=6 , b=6

# # 3. even/odd check
# # num=7
# # if num % 2==0:
# #   print("even")
# # else:
# #     print("odd")

# # 4.voting logic
# # age=23
# # if age >=18:
# #     print("eligible to vote")
# # else:
# #     print("apply for voting")

# # 6.boolean variable
# # is_raining = True
# # if is_raining:
# #     print("take an umbrella.")

# # 7.second condition keyword=else
# x=2
# # if x>0:
# #     print("positive")
# # else :
# #     x==0
# #     print("zero")

# # 8.if else example
# # temperature=32
# # if temperature > 30:
# #     print("hot")
# # else:
# #     print("cold")

# # 9.multiple statements under if= yes 
# # a=10
# # if a > 5:
# #     print("greater than 5")
# #     print("check complete")

# # 10.pass statement
# # The pass statement is a null operation - nothing happens when it executes.
# # It serves as a placeholder.
# # x=3
# # if x > 0:
# #     pass

# # 11.grading system (elif chain)
# # score=86
# # if score >=90:
# #     print("grade a")
# # elif score >=80:
# #     print("grade b")
# # else:
# #     print("grade c")

# # 12. and operator
# # num=18
# # if num > 10 and num < 20:
# #     print("number is between 10 and 20")

# # 13.or operator
# # day="saturday"
# # if day=="saturday" or day=="sunday":
# #     print("weekend")

# # 14.short hand if
# # if a > b: print("apple")

# # 15.short hand if else
# # if score >= 50: result = "Pass" else "Fail"

# # 16. not operator
# # is_locked=True
# # if not is_locked:
# #     print("access granted")

# # 17. default values
# # final_name=""
# # user_input="guest"
# # final_name= user_input if user_input else "guest" 
# # print(final_name)

# # 18.logical truth
# # (True or False)False
# # True or False= True and false=False

# # 19. range checking 
# # speed=70
# # if speed>=60 or speed <=100:
# #     print("speed is within range")

# # 20.combining operator
# # not and or
# # and=true, True
# # or= True,False
# # not=False

# # 21.nested if (positive . even)
# # num=8
# # if num > 0:
# #     if num % 2==0:
# #         print("positive and even")

# # 22.authentication logic
# # username="admin"
# # password="1234"
# # is_blocked=False
# # if username == "admin" and password=="1234" and not is_blocked:
# #     print("welcome")

# # 23.license eligibility 
# # age=18
# # learner_permit=True
# # if age>=18:
# #     if learner_permit:
# #         print("ready for test")
# #     else:
# #         print("apply for permit")
# # else:
# #     print("too young")

# # 24.complex truth table
# # false or true and False
# # false or true=True
# # true and false=False

# # 25.nested ternary assignment

# # add1 = input("Enter Your addtion value 1 : ")
# # add2 = input("Enter Your addtion value 2 : ")
# # final1 = int(add1) + int(add2)
# # print("total is  ",final1 )

# name="nandini love kishu"
# print(name)
    
# wedsdate={(3)}
# print(wedsdate)
        
# # text= "python"
# # for python in text:
    
text="developer" 
vowels="aeiou"
count=0
for i in text:
    if i in vowels:
        count += 1
       
# print("vowel count:",count)   
# x=[1,2]
# match x:
#     case 1|2 :
#         print("fiest one run")
#     case 1:
#         print("not run")






