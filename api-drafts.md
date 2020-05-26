This page contains the drafts for the design of the Platform API. It is important to note that this draft is not complete and several sub-trees are only noted as an input to be considered and properly defined or pruned in later stages of the development.

Authentication to the entire API supports Digest Auth and Keycloak OAuth.

```
/<tomcat-context>/api
├── /rest
│   ├── /coaches -> Coach management
│   │   └── /{id}
│   │       ├── /instantiate/ POST -> Instantiates coach with given id
│   │       ├── /resume/ POST -> Resumes coach with given id
│   │       ├── /questions
│   │       │   ├── /first/ GET -> Retrieves first question of coach
│   │       │   ├── /last/ GET -> Retrieves last question of coach
│   │       │   ├── /current/ GET -> Retrieves last modified question of coach
│   │       │   └── /{qid}/render/ GET -> Retrieves a text/html representation of the question
│   │       ├── /answers/{qid}/ POST -> Updates answer for given qid with request body
│   │       └── /hooks -> Webhooks related to a specific questionnaire could be here
│   ├── /login POST -> Serve as a trigger to login unauthenticated users
│   ├── /users -> User management
│   │   ├── / POST -> Create a new user with data from payload !Requires Admin role!
│   │   ├── /render GET -> Retrieves a text/html representation of all users of the company
│   │   └── /{id}
│   │             GET -> Retrieves a json representation of the user with given id
│   │             PUT -> Updates user with given id with data in payload !Requires Admin role!
│   │             DELETE -> Deletes user with given id !Requires Admin role!
│   ├── /admin -> General configuration and administrative functions
│   │   ├── / GET -> Retrieves the admin dashboard
│   │   └── /audits/{cid} GET -> Retrieves audit logs for company with given id
│   ├── /companies/
│   │   ├── GET -> Retrieve the id of the company for the logged in user
│   │   └── /{cid}/widget/ GET -> Retrieve a widget containing user activity
│   ├── /badges/ GET -> Retrieve rendered badges table
│   ├── /dashboard/ GET -> Retrieve rendered dashboard page
│   ├── /resetPassword/
│   │   ├── /create POST -> Creates new password reset token with with email and company
│   │   └── /verifyToken/{tid} POST -> Verify transferred token and reset password to given value
│   ├── /resources/{coach}/{lib}/{file} GET -> Retrieves the file from the library of the given coach
│   └── /signUp/
│       ├── /user/
│       │          GET -> Retrieve rendered signup form
│       │          POST -> 
│       └── /company/
├── /replica "Remote synchronization"
│   └── /master "Local server instance"
│       ├── /clone/{id} POST -> Clones the company from the configured remote 
│       ├── /push POST -> Pushes a file to the remote server
│       └── /pull POST ->
└── /data "Endpoint for external data access"
    ├── /coaches GET -> Lists all instantiated fully qualified coach names (fqnc)
    ├── /recommendations GET -> Lists all recommendations
    ├── /{fqnc}/answers GET -> Lists all answers of a defined fqnc
    ├── /{fqnc}/rating GET -> Lists the rating of a defined fqnc
    └── /{fqnc}/skills GET -> Lists the skills of a defined fqnc
```