# Authentication

This page describes how authentication works in the CySec platform.

## Auth System

There are two types of authentication in the CySec platform.
There are company users which are the main way to authenticate.
You need a company user to log into the application.
Everything a user does is logged in an audit log and their company user account is used to identify the user.

Then there are admin users.
They are completely separate from the company users.
The only use case for an admin user is to access the admin page at `/admin`.
The admin page primarily contains the audit log for each company.

Note that the admin users are global to an installation of the CySec platform whereas company users are local to a company.
This means there could be multiple users with the same name as long as they belong to different companies.

## Company Users

You can access the user management page by clicking on the people icon in the upper right of the dashboard page, or 
you can enter the URL below in your browser:

```
<instance>/app/users.jsp
```

The user management page looks like this:

![users](images/users.png)


To add a user, click on `add user` and fill in the form. Then click on `add`.

To edit a user, click on the pen icon, which is located on the right border of the roles column.
Then change the fields you want and confirm your changes by clicking on `edit`.

### Roles

A role can grant access to critical pages and methods.

Currently, only the `Admin` role is used. Note: this is not the same as a platform admin, as discussed above.

The roles field must contain all roles, each separated by a comma. For example:
```
Admin,CustomRole,AnotherRole
```

### Lock

A lock can be assigned to a user. A locked user can not log-in.
Available locks are:

- `None`: User is not locked and can log-in.
- `Pending`: Is added to new users of this company. A company admin must confirm the new users by changing the lock to `None`.
- `Locked`: Is added to users, which should not be able to log-in anymore, eg. they left the company or misbehave.

### Language

Change the language of a user by click on the dropdown field `language`. All provided languages are listed here.

Please note: The used language is read in the following order:

1. OIDC header
2. User language
3. Browser language

### New Company and User Registration

New companies and users can be registered like follows:

Open your browser and navigate to:
```
/<instance>/public/signup
```

Then click on `My company is not listed`.

![Signup](uploads/a7b022d5144b65d96cbeffab7643b50b/Signup.png)

After that fill in your company data and click on `Sign Up`.

![Register](uploads/feeb3be7951270de79fe460fd113bfce/Register.png)

After submitting, your company will be created with you as a company admin.

Similarly, you can register a new user for an existing company if you don't click `My company is not listed`.
Instead, you select the company you want to create a user for. 

## Technical implementation

This section will explain how authentication is technically implemented.

### Auth flow

The authentication system relies on servlet filter.
There are different filters that make sure the client is sufficiently authenticated to access a certain page.

The below sequence diagram illustrates the components involved during a regular client request based on the example of 
the coach endpoint. Note that the actual authentication is more complex though this graphic should only provide a broad 
overview of what happens.

![Untitled__1_](auth-filter-flow.png)

```
title Authentication sequence

Client->Tomcat:request coach
Tomcat->Filter: invoke filter chain
Filter->Authentication: authenticate()
Filter<--Authentication:
Client<--Filter: Force popup
Client->Filter: Provide credentials
Filter->Authentication: authenticate()
Filter<--Authentication:
Tomcat<--Filter:
Tomcat->Dashboard: forward request
Dashboard->CAL: get loaded Dashboard
Dashboard<--CAL:
Dashboard->CAL: get recommendations
Dashboard<--CAL:
Dashboard->CAL: get badges
Dashboard<--CAL:
Client<-Dashboard: Return dashboard
```

### Auth filters

As stated above, servlets filters are the main technique employed to enforce authentication in the CySec platform.
Below, the auth filter system is explained.

By default, no resource class or method is protected.
To protect a resource class or method, annotate a filter using the `@<name-binding>` annotation.

You should add some AuthStrategies to a filter.
The request will be checked using to the first matching strategy.

Available filters are:
* AuthFilter with `@Secured` annotation. Provides default user authentication by supporting the strategies:
    * `BasicAuthStrategy`
    * `HeaderAuthStrategy`
* AdminFilter with `@SecuredAdmin` annotation. Provides server admin authentication by supporting the strategies:
    * `AdminAuthStrategy`
* ReplicaFilter with `@SecuredReplica` annotation. Provides  replica token authentication by supporting the strategies:
    * `ReplicaAuthStrategy`

#### AuthStrategy

An auth strategy defines how the credentials are extracted from a request and how they are validated.

![filters.svg](filters.svg)

In the image above shows all filters:

- `BasicAuthStrategy`: Extracts the company id, username (or email) and password from the `Authorization` header field.
The values of this header field is Base64 encoded and has following plain format:

        <company_id>/<username>:<password>
  or

        <company_id>/<email>:<password>
  This strategy verfies, that the company and user exists and that the password matches.
The roles of the user are validated as well to verify the authorization of the user.
- `HeaderAuthStrategy`: Extracts the company id, username, email, firstname, surename and locale from the OIDC Headers
defines in the configuration.
This method does not check the password, because the proxy must redirect the request to an authentication instace first
(We use Keycloak). Please make sure, you disabled this stategy if you dont use a proxy to check this headers.
But the roles of the user are verfied as well.
- `AdminAuthStrategy`: Extracts the admin name and password from the `Authorization` header field. 
The format of this header field is:

        <admin_prefix>/<username>:<password>
  Those values are validated by this strategy and can be configurated.
- `ReplicaAuthStrategy`: Extracts the company id and replica token from the custom `x-cysec-replica-token` header field.
The value of this header field has following format:

        <company_id>/<replica_token>
  This strategy verfies, that the company exists and that the token matches.


Additionally, to the strategies listed above there's the `DummyAuthStrategy`.
It doesn't authenticate really authenticate the user and instead just provides static credentials that are always valid.
This auth strategy can be used in development to disable authentication.

### Filter usage

The auth package contains the relevant classes and interfaces that govern authentication. 
At time of writing the application didn't support sessions though some conceptual effort has been made to prepare integration. 
Thus, a user goes through the entire authentication cycle on every request.

Unfortunately, it is not possible to access the servlets classes inside the webapp. 
For this reason, the AppFilter invokes a request to /login in order to trigger login.

To protect a resource simply provide the `@Secured` annotation. 
For some resources (such as signup and reset password) it doesn't make sense to setup access control, 
so the `@Secured` annotation is by no means mandatory.

```java
@Secured
@DenyAll
@Path("rest/dashboard")
public class Dashboard {

```
Tomcat will automatically find a provider that implements the extension interface, which is the AuthFilter.

```java
@Provider
@Secured
public class AuthFilter extends AbstractFilter implements ContainerRequestFilter {
```

Based on the headers in the request, AuthFilter determines which authentication strategy to use:
- Header auth (for keycloak)
- Basic auth usual username/password
- Admin auth locally configured admin for application

For the replication mechanism there is a separate annotation and dedicated authentication filter.

### Web.xml

Since we want to protect both the API and the /webapp content with Authentication by AuthFilter a filter has to be
mapped to the appropriate URL pattern.
Unfortunately, the class provided in <filter> has to derive the Filter.class of `javax.servlet.Filter` and therefore implement "doFilter()". 
During the execution of doFilter(), the application is within the scope of Servlets, which is one layer underneath Jersey.
That means there is no access to injected classes, such as CAL or Config. As a workaround, we place a Post call to the `Login` class which is an `@Secured` resource. 
That way the filter() method from the `ContainerRequestFilter` is executed.

```xml
<filter>
    <filter-name>AuthFilter</filter-name>
    <filter-class>eu.smesec.cysec.platform.core.auth.AuthFilter</filter-class>
</filter>

<!-- Protects app from unauthorized users -->
<filter-mapping>
    <filter-name>AuthFilter</filter-name>
    <url-pattern>/app/*</url-pattern>
</filter-mapping>
```

## Configuration

This section describes how the authentication of the platform can be configured.

### Basic Auth

`/Users` endpoint allows CRUD operations for users stored in the XML backend. 
Those users may login to the webapp in /app with the username/email and password set during registration.
Since neither email nor username are unique across companies, the company id has to be passed along with a trailing 
slash '/' like so: 'fhnw/nic' ('nic' as username and 'fhnw' as company).

The password can be reset on the URL `/public/resetPassword/`
The registration page is on the URL `/public/signUp/`

### Dummy Auth

To enable dummy authentication `cysec_authentication_scheme` needs to be set to `dummy` (case sensitive). If done so
the authenticator will return always `acme` as company and `anonymous` as username.

Furthermore, the company acme needs to be created. For this reason the following things need to be done:
1. create a directory named `<config_base>/<datadir>/<instance_name>/acme`
2. create a file `users.xml` in this directory containing the following content
   ```
   <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
   <company xmlns="https://smesec.eu" companyname="ACME" id="acme">
      <user id="0" username="anonymous" email="test@example.com" firstname="" surname="" lock="NONE">
        <role>Admin</role>
      </user>
   </company>
   ```

### Admin Auth

The `/api/AdminPage` is accessible to statically defined users in the cfgResources file. Even if a user is already 
authenticated (eithe via Basic or OAuth) one has to enter the admin password.
- `cysec_admin_prefix, _admin_` The site admin identification prefix (serves as company filler)
- `cysec_admin_users` The users eligible to authenticate as admin
- `cysec_admin_password` The site admin password


### External Auth

Users may also login with an externally provided authentication based on header fields.
The AuthFilter checks an incoming request for the required headers (set by a authentication proxy) and Basic Auth or 
Admin Auth if not all necessary headers fields are found. The following headers must be included in the header:
- `username` Display name for user
- `company` The company the user is registered with
- `email`  The email address used to register the account
- `First name` User first name
- `Last name` User last name

It is possible to configure the Oauth header names in a configuration file `/var/lib/cysec/etc/cysec.cfgResources.cfg` 
like below

```
  cysec_authentication_scheme`, Basic, Basic username&password authentication
  string, cysec_authentication_property, Authorization, The auth header
  string, cysec_header_username, oidc_claim_preferred_username, The OAuth username
  string, cysec_header_email, oidc_claim_email, The OAuth email
  string, cysec_header_company, oidc_claim_company, The OAuth company
  string, cysec_header_firstname, oidc_claim_given_name, The OAuth firstname
  string, cysec_header_lastname, oidc_claim_family_name, The OAuth lastname
```



