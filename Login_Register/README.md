# Overview:
This microservice privdes user authentication and session managemnt 
-Register a new account
-Log into the application
-Access routes
-Logout

# Communication Contract 
url: http://127.0.0.1:5000 or http://localhost:5000

# Requesting Data (Register)
endpoint- /register
Method- POST
Parameters:

Field       type        Description
username    string      Username between 4-20 characters then stores it into a database
password    string      Password between 4-20 characters then stores it into a database 


--------
import requests

session = requests.Session()

url = "http://127.0.0.1:5000/login"

data = {
    "username": "testuser",
    "password": "mypassword"
}

response = session.post(url, data=data)

print(response.status_code)
print(response.url)
--------

# Requesting Data(Login)
endpoint- /login
Method- POST
Parameters

Field       type        Description
username    string      Username between 4-20 characters and if the data is in the database then logins in the user
password    string      Password between 4-20 characters and if the data is in the database then logins in the user

# Example Request
------
import requests

session = requests.Session()

session.post(
    "http://127.0.0.1:5000/login",
    data={
        "username": "testuser",
        "password": "mypassword"
    }
)

response = session.get("http://127.0.0.1:5000/dashboard")

print(response.status_code)
print(response.text)

-----

# Recieving (Sucessfull Login)
Response- Redirects user to the /dashboard or whatever main program the user will acess 


# Recieving(Failed Login)
Response- The user remains on /login with being redirected and the seesion is not created

# Recieving(Successful Registration)
Response- Redirects the user to /login 


# UML Sequence Diargram

+--------+          +-------------+          +-----------+
| Client |          | Flask App   |          | Database  |
+--------+          +-------------+          +-----------+
     |                     |                       |
     | POST /register      |                       |
     | username/password   |                       |
     |-------------------->|                       |
     |                     | Check username        |
     |                     |---------------------->|
     |                     |                       |
     |                     | Username available    |
     |                     |<----------------------|
     |                     |                       |
     |                     | Hash password         |
     |                     | Store new user        |
     |                     |---------------------->|
     |                     |                       |
     |                     | Commit changes        |
     |                     |---------------------->|
     |                     |                       |
     | Redirect to /login  |                       |
     |<--------------------|                       |
     |                     |                       |
     | POST /login         |                       |
     | username/password   |                       |
     |-------------------->|                       |
     |                     | Query user            |
     |                     |---------------------->|
     |                     |                       |
     |                     | Return user data      |
     |                     |<----------------------|
     |                     |                       |
     |                     | Verify password       |
     |                     | Create session        |
     | Redirect /dashboard |                       |
     |<--------------------|                       |
     |                     |                       |
     | GET /dashboard      |                       |
     |-------------------->|                       |
     |                     | Verify session        |
     |                     |                       |
     | Return dashboard    |                       |
     |<--------------------|                       |