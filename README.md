PS C:\Users\JEBAVINCEBALAROSINI\Downloads\DevDeploy> docker compose down
[+] down 3/3
 ✔ Container devdeplo... Removed 5.2s
 ✔ Container devdeplo... Removed 1.3s
 ✔ Network devdeploy_... Removed 0.4s
PS C:\Users\JEBAVINCEBALAROSINI\Downloads\DevDeploy> docker compose up -d
[+] up 3/3
 ✔ Network devdeploy_... Created 0.2s
 ✔ Container devdeplo... Started 1.3s
 ✔ Container devdeplo... Started 1.7s
PS C:\Users\JEBAVINCEBALAROSINI\Downloads\DevDeploy> Invoke-RestMethod -Uri http://localhost:8000/notes -Method GET

id title                 
-- -----                 
 1 My First Database Note


PS C:\Users\JEBAVINCEBALAROSINI\Downloads\DevDeploy> Invoke-RestMethod -Uri http://localhost:8000/notes -Method GET

id title                 
-- -----                 
 1 My First Database Note


PS C:\Users\JEBAVINCEBALAROSINI\Downloads\DevDeploy> Invoke-RestMethod -Uri http://localhost:8000/notes -Method GET

id title                 
-- -----                 
 1 My First Database Note


PS C:\Users\JEBAVINCEBALAROSINI\Downloads\DevDeploy> Invoke-RestMethod -Uri http://localhost:8000/notes -Method GET

id title                 
-- -----                 
 1 My First Database Note


PS C:\Users\JEBAVINCEBALAROSINI\Downloads\DevDeploy> Invoke-RestMethod -Uri http://localhost:8000/notes -Method GET

id title                 
-- -----                 
 1 My First Database Note


PS C:\Users\JEBAVINCEBALAROSINI\Downloads\DevDeploy> 