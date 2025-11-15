#single line comment '''multiline comment'''
#first program
'''name = "KRISHNA BULIYA"
age = 22
print(name)
print(age)
print("Krishna is a genius")'''
#second program
'''name= input("what is your fav. person name : ")
print(name.upper()) #string(name wala),mathod(upper)
print(name.lower())
print(name.find('a')) #0,1,2,3,4,5,6,7...
print(name.replace("krishna", "bulia"))
print("krishna" in name) #keywords(in ke vjh se (true,false))
print("bulia" in name)  
print(" ooooo " + name)   #Concatenation'''
#third program
'''x=5
a=x+2
print(a)
b=x-2
print(b)
c=x**2
print(c) #using power
d=x/2
print(d)
print(5 % 2) #reminder
print(5 // 2) #. ke baad vali digite gyab
print(5 * 2) 
s = 1+3*2 #/,* firstwork than +,- work  
print(s)
print(3<2)
print (3>2)
print(3==2) # != not'''
#4th program (conditions) (calculator,range)
'''a = input("enter first no : ") 
operator = input("enter opreter : ")
b = input("enter second no : ")
#a=int(a)
#b=int(b)
if operator == "+":
    print(int(a) + int(b))
elif operator == "-":
    print(int(a) - int(b))
elif operator == "*":
    print(int(a) * int(b))
elif operator == "/":
    print(int(a) / int(b))
elif operator == "%":
    print(int(a) % int(b))
else:
    print("invelid operator")
# range(0,1,2,3,4,5,6,.............)
number=range(5)
print(number)'''
# 5th program (loops)
'''for i in range(0,10):
    print(i*"*")
for i in range(9):
    print(i*"*")'''