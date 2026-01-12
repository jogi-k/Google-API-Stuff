# Google-API-Drive - Experiments


## Access 

There are two ways to define / get access 

* Via the OAuth 2.0 (user)
* Via Service-Account

I still do not fully understand the intended use-cases, but that's what I think I understood:

### Via OAuth 2.0 

* On first call of the API you/the user is redirected to the browser and have to allow the access.
* This creates a seperate token which is locally stored
* On further calls the stored token is used and access is granted w/o new Browser-login

This use-case is e.g. when One App is performing "intelligent stuff" and needs to access similar resources of different users. 
Standard Use-Case when writing Apps for more than one user, eg. when accessing users calendar and doing something usefull with it.
 
### Via Service-Account

* This creates an additional user, a service-user
* The API-access by this user needs to be given on a resource-base, you share that explicit resource - like usual - with a user, iin this case with that additional service-user
* Does not need to allow access on first run via browser
* Is intended for automation 

This use-case is for accessing a concrete resource of a concrete user to automate some otherwise cumbersome manual work.

### Creation

Both access-possibilities are created/configured in the Google Cloud Console.



## Experiments

### gdrive_writer.py

does not work, problems with access-rights

### gdrive_reader.py

Creates a top-level list of files in folder, folder to be given

### gdrive_tree.py

Walks along the directory-tree in the given google-drive-folder and creates a Linux-tree-like output, additionally outputs the mimeType.

### gdrive_get_xml.py

Walks along the directory-tree in the given google-drive-folder and creates a copy of the directory-structure locally.   
All found XML-files are copied locally at the similiar tree-place in the local structure.

