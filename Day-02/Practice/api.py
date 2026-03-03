import requests

api_url = 'https://jsonplaceholder.typicode.com/todos/1'
response = requests.get(url=api_url)
print(response)

# print(dir(response))

print(response.json())
print(type(response.json()))

for key, value in response.json().items():
     print(key, value)

     for key, value in response.json().items():
          if key == "completed":
               if value == False:
                    print("The data is not completed in server")
