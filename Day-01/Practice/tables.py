num = int(input("Enter the number you want the table for:"))

#String formating "f"
name = input("Enter your name: ")
print(f"Hello {name} here is the table:")

for i in range(1, 11):
     #print(num, 'x', i,'=', num*i)
     print(f" {num} x {i}= {num*i}") # string formating
