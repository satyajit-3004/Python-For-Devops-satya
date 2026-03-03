a = [100, 200, 300, True, 4.6, 'satya'] #1st way to create a list
print(type(a))
a.append(455)
print(a)

cloud = list() # 2nd way to create a list
print(type(cloud))
cloud.append('AWS')
cloud.append('Azure')
cloud.append('gcp')
cloud.append('ibm')
cloud.append('alibaba')
cloud.append('utho')
print(cloud)

print("Length of the list is: ", len(cloud))
print("world leader for cloud service provider is:", cloud[0])
print("Indian cloud service provider is:", cloud[5])
print("Indian cloud service provider is:", cloud[-1])

print(dir(cloud))
print(cloud.count.__doc__)
print(cloud.append.__doc__)
print(cloud.remove.__doc__)
print(cloud.sort.__doc__)
print(cloud.extend.__doc__)

for clouds in cloud:
     if clouds == "AWS":
          print(f"'{clouds}' Market Leader + covered course")
     elif clouds == "utho":
          print(f"'{clouds}' Indian Cloud")
     elif clouds == "Azure" or cloud == "gcp":
          print(f"'{clouds}' DevOps - Zero to Hero Me vo bhi cover karoonga")
     else:
          print(f"'{clouds}' cover nahi honge")