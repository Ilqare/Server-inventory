\# Server Inventory: Requirements



\## Description

A console application that manages a list of servers through our own CRUD API

(FastAPI) and looks up the location of a server IP using the public API ipwho.is.



\## User stories and acceptance criteria



1\. As an admin, I want to add a new server so that I can keep track of my inventory.

&#x20;  - Given a non-empty name (max 50 chars) and a valid IP, the server is created and the API returns 201.

&#x20;  - Given an empty name or an invalid IP, the API returns 422 and nothing is saved.



2\. As an admin, I want to view all servers or one server by ID.

&#x20;  - For an existing ID, the server is returned with 200.

&#x20;  - For a missing ID, the API returns 404.



3\. As an admin, I want to update a server's data.

&#x20;  - For an existing ID with valid data, the server is changed and returned.

&#x20;  - For a missing ID, the API returns 404.



4\. As an admin, I want to delete a server.

&#x20;  - For an existing ID, the server is removed and the API returns 204.

&#x20;  - After deletion, the server no longer appears in the list.



5\. As an admin, I want to see the location of a server's IP.

&#x20;  - If the public API answers, country, city and provider are shown.

&#x20;  - If it fails or times out, a clear error message is shown and the app does not crash.



6\. As an admin, I want only authorized users to change data so that nobody can edit or delete my inventory by accident or on purpose.

&#x20;  - Create, update and delete requests with a valid X-API-Key header work as before.

&#x20;  - Create, update and delete requests with a missing or wrong key return 401 and nothing is changed.

&#x20;  - If no API key is configured on the server, all write requests return 401.

&#x20;  - Listing and reading servers does not need a key.

