import requests
import json
url="https://jsonplaceholder.typicode.com/posts"
resp=requests.get(url)
if resp.status_code == 200:

    data = resp.json()

    with open("posts.json", "w") as file:
        json.dump(data, file, indent=4)


    print("Posts fetched successfully!")
    print("Total posts:", len(data))
    print("Data saved to posts.json")

else:
    print("Error:", resp.status_code)
