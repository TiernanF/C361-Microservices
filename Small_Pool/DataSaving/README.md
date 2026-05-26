# Save Documents Microservice

## Description
This microservice provides REST API to save, retrieve, and delete documents in a database associated with users

## Request Data
To request data, send HTTP requests to the endpoints running on http://localhost:5002

### Save Document
**Endpoint:** `POST /api/data/save`
**Headers:** `Authorization: Bearer <token>`, `Content-type: application/json`
**Required Parameters in JSON body:**
`user_id` (string): ID of user
`document_title` (string): Name of document
`content` (string): Actual content to be saved

#### Example call in python:
```
import requests
url = "http://localhost:5002/api/data/save"
headers = {"Authorization": "Bearer abc123_token"}
payload = {
    "user_id": "user_01",
    "document_title": "Example_Doc"
    "content": "This is an example text"
}
response = requests.post(url, json=payload, headers=headers)
```
### Retreive Document
**Endpoint:** `GET /api/data/retrieve/<user_id>`
**Headers:** None
**Required Parameters:** User_id in url path

#### Example call in python:
```
import requests
url = "http://localhost:5002/api/data/retrieve/user_1"
response = requests.get(url)
```
### Delete Document
**Endpoint:** `DELETE /api/data/delete/<document_id>`
**Headers:** `Authorization: Bearer <token>`
**Required Parameters:** document_id in url path

#### Example call in python:
```
import requests
url = "http://localhost:5002/api/data/delete/doc_123"
headers = {"Authorization": "Bearer abc123_token"}
response = requests.delete(url, headers=headers)
```

## Receiving Data
Microsesrvice responds with standard HTTP status code and JSON object containing results or error message
#### Example:
```
{"success": true,
"message": "Document saved",
"document_id": "document_1"
}
```

## UML Diagram for saving documents
[Client]
   |
   |--- 1. HTTP POST: /api/data/save (JSON: user_id, title, content) --->
   |                                                                  [API]
   |                                                                    |
   |                                                                    |--- 2. INSERT into saved_documents --->
   |                                                                    |                                     [DB]
   |                                                                    |                                       |
   |                                                                    |<-- 3. Transaction Success ------------|
   |                                                                  [API]
   |                                                                    |
   |<-- 4. HTTP 201 Created (JSON: success, document_id) ---------------|
[Client]