#for and While loops
for x in "PYTHON":
    print(x)
print("***********************")
for x in ['a','b','c']:
    print(x)
print("***********************")
for y in range(5):
    print(y)
for z in range(2,10):
    print(z)
for z in range(0,10,2):
    print(z)
names=["AJohn","Priya","Merry"]
found=False
for name in names:
    if name.startswith("J"):
        print(name)
        print("Found")
        found=True
        break
if not found:
        print("Not found")
print("**********************")
# in python flag is not required
anames=["Deo","DSing Deo","Bhanja"]
for aname in anames:
    if aname.startswith("D"):
        print("Found")
        break;
else:
    print("Not found")
print("***********While loop************")
guess=0
answer=5
while answer != guess:
    guess=int(input("Guess the number: "))