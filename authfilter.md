The below sequence diagram illustrates the components involved during a regular client request based on the example of the coach endpoint. Note that the actual authentication is more complex though this graphic should only provide a broad overview of what happens.

![Untitled__1_](uploads/0c226d9cc01ef4f6faa55c4aef267299/Untitled__1_.png)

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

## Detailed view
The auth package contains the relevant classes and interfaces that govern authentication. At time of writing the application didn't support sessions though some conceptual effort has been made to prepare integration. Thus a user goes through the entire authentication cycle on every request.

Unfortunately, it is not possible to access the servlets classes inside the webapp. For this reason, the AppFilter invokes a request to /login in order to trigger login.

To protect a resource simply provide the @Secured annotation. For some resources (such as signup and reset password) it doesn't make sense to setup access control, so the @Secured is by no means mandatory.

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