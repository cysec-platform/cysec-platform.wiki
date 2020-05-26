# Admin

It is possible to configure multiple admins for every instance of a CySeC platform. A server admin is not the same as a company admin user. A server admin has global access to the instance and all of its company data.

An admin may access the admin page by navigating to:
```
http(s)://<instance>/admin
```

The page shows a  list of all installed companies and their audit entries.

![Admin](uploads/270b50b8e3081f12b044f3c23e0431d8/Admin.png)

The admin page is only accessible if the credentials of a server admin are used, as this page is protected by the [AdminFilter](framework/api/filters).