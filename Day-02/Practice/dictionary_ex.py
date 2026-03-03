info = {"name":"satya", 
     "age":22,
     'city':'Balasore',
     'qualification':'B.Tech',
     'married':False,
     'salary':22.5,
     'favourits':['movies', 'cricket', 30]
}

print("I live in", info['city'])
print("I love", info.get('favourit', 'Not Found'))

info.update({'village':'Nidhubani'})
print(info)

print(dir(info))
print(info.get.__doc__)


for i in info:
     print(i)

for key in info.keys():
     print(key)

for value in info.values():
     print(value)

for key,value in info.items():
     print(f"{key}: {value}")