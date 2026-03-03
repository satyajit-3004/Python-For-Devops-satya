# for loop
# for env in range(5):
#      env = input("Enter the enviroment: ")
#      if env == "prod":
#           print("Don't deploy on friday")
#      elif env == 'stg':
#           print("Take backup & test well")
#      elif env == 'Test':
#           print("Test it well")
#      else:
#           print("Safe to deploy any day")


# for i in range(1, 20):
#      if i % 2 == 0:
#           print(i)



# list = [10, 20, -5, 30, -54, 60, -3]
# positive = []
# negative = []
# for i in list:
#      if i > 0:
#           positive.append(i)
          
#      else:
#           negative.append(i)
          
# print("negative:", negative)
# print("positive:", positive)


# for i in range(1, 21):
#      if i % 3 == 0 and i % 5 == 0:
#           print(i)



# while loop
# suraj = "chand"
# while suraj == "chand":
#      print("while loop") 
#      break

# real world
choice = input("Enter the choice (Prerss q to Quit): ")

while choice != 'q':
     num = int(input("Enter the number you want the table for:"))
     name = input("Enter your name: ")
     print(f"Hello {name} here is the table:")
     
     for i in range(1, 11):
          #print(num, 'x', i,'=', num*i)
          print(f" {num} x {i}= {num*i}") # string formating
          choice = input("Enter the choice (Prerss q to Quit): ")
