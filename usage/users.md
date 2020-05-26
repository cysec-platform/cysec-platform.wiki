# User Management

You can access the user management page by clicking on the people icon in the upper right of the [dashboard](usage/dashboard) page, or you can enter the URL below in your browser:

```
<instance>/app/users.jsp
```

The user management page looks as follows:

![users](uploads/39d68c6395908630e589734b815c26f1/users.png)

# Add a user

To add a user, click on `add user` and fill in the form. Then click on `add`.

# Edit a user

To edit a user, click on the pen icon, which is located on the right border of the roles column. Then change the fields you want and confirm your changes by clicking on `edit`.

## Roles

A role can grant access to critical pages and methods.

Currently, only the `Admin` role is used. More information about the admin role can be found [here](framework/api).

The roles field must contain all roles, each separated by a comma. For example:
```
Admin,CustomRole,AnotherRole
```

## Lock

A lock can be assigned to a user. A locked user can not log-in.
Available locks are:

- `None`: User is not locked and can log-in.
- `Pending`: Is added to new users of this company. A company admin must confirm the new users by changing the lock to `None`.
- `Locked`: Is added to users, which should not be able to log-in anymore, eg. they left the company or misbehave.

## Language

Change the language of a user by click on the dropdown field `language`. All provided languages are listed here.

Please note: The used language is read in the following order:

1. OIDC header
2. User language
3. Browser language

# Replica

The replica token is shown below `Replica token`. Please do not share this token to others, except they are company admins. This token is used for the [Replica](setup/replica) mechanism.
