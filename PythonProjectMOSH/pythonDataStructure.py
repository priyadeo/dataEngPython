##List
letters=["a","b","c","d"]
matrix=[[0,1],[2,3]]
zeros=[0] * 5
combined= zeros + letters
numbers= list(range(20))
chars=list("Hello world")
print(len(chars))

#accessing Items in list
letters[0]='A'
print(letters[0])
print(letters[-1])
print(letters)
print(letters[0:3])
print(letters[:3])
print(letters[0:])
print(letters[:])

num=list(range(20))
print(num)
print(num[::2])
print(num[-1])
print(num[::-1])
print(num[::4])

##Unpacking lists
num1=[1,2,3]
# first=num1[0]
# second=num1[1]
# third=num1[2]

first,second,third=num1
print(first)
print(second)
print(third)

num2=[1,2,3,3,4,5,5,5,6]
first,second,*others=num2
print(first)
print(second)
print(*others)

num3=list(range(10,20))
print(num3)
first,*others=num3
print(first)
print(*others)

first,*others,endl=num3
print(first)
print(*others)
print(endl)

#looping over lists
for index,letter in enumerate(letters):
    #print(letter)
    #print(letter[0],letter[1])
    print(index,letter)

#Adding or removing elements
#add at the end use append()
letters.append("e")
letters[0]="a"
print(letters)

#to add at a specific position we use insert()
letters.insert(0,"-")
print(letters)

#Remove
# To remove from the end then we should use pop()
letters.pop()
letters.pop(0)
print(letters)
#if we dont know the index the we can use remove() the letter then it will
#remove the first occurance of the letter.
letters.remove("b")
print(letters)

#With Del we can remove a range of items
letters.append("e")
letters.insert(1,"b")
print(letters)
# del letters[0:3]
# print(letters)
# #letters.clear()
# print(letters)

#Finding items
print(letters.index("a"))
if "f" in letters:
    print(letters.index("f"))
else:
    print("Not in letters")
#Remove all the objects use clear()
#sorting lists
num4=[3,51,2,8,6]
# num4.sort()
# num4.sort(reverse=True)
print(sorted(num4))
print(num4)





