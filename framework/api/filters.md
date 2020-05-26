This section explains the concept of the platform authentication.

# Filters

By default no resource class or method is protected. To protect a resource class or method, annotate a [filter](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/blob/master/cysec_backend/src/main/java/eu/smesec/platform/auth/AbstractFilter.java) using the `@<name-binding>` annotation. 

You should add some [AuthStrategies](#authstrategy) to a filter. The request will be checked using to the first matching strategy.

Available filters are:
* [AuthFilter](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/blob/master/cysec_backend/src/main/java/eu/smesec/platform/auth/AuthFilter.java) with `@Secured` annotation. Provides default user authentication by supporting the strategies:
    * `BasicAuthStrategy`
    * `HeaderAuthStrategy`
* [AdminFilter](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/blob/master/cysec_backend/src/main/java/eu/smesec/platform/auth/AdminFilter.java) with `@SecuredAdmin` annotation. Provides server admin authentication by supporting the strategies:
    * `AdminAuthStrategy`
* [ReplicaFilter](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/blob/master/cysec_backend/src/main/java/eu/smesec/platform/auth/ReplicaFilter.java) with `@SecuredReplica` annotation. Provides  replica token authentication by supporting the strategies:
    * `ReplicaAuthStrategy`

## AuthStrategy

An auth strategy defines how the credentials are extracted from a request and how they are validated.

![filters.svg](uploads/434cca6fb3669fb1107c24f4a77deb4c/filters.svg)

In the image above shows all filters:

- `BasicAuthStrategy`: Extracts the company id, username (or email) and password from the `Authorization` header field. The values of this header field is Base64 encoded and has following plain format:

        <company_id>/<username>:<password>
  or

        <company_id>/<email>:<password>
  This strategy verfies, that the company and user exists and that the password matches. The roles of the user are validated as well to verify the authorization of the user.
- `HeaderAuthStrategy`: Extracts the company id, username, email, firstname, surename and locale from the OIDC Headers defines in the configuration. This method does not check the password, because the proxy must redirect the request to an authentication instace first (We use Keycloak). Please make sure, you disabled this stategy if you dont use a proxy to check this headers. But the roles of the user are verfied as well.
- `AdminAuthStrategy`: Extracts the admin name and password from the `Authorization` header field. The format of this header field is:

        <admin_prefix>/<username>:<password>
  Those values are validated by this strategy and can be configurated.
- `ReplicaAuthStrategy`: Extracts the company id and replica token from the custom `x-cysec-replica-token` header field. The value of this header field has following format:

        <company_id>/<replica_token>
  This strategy verfies, that the company exists and that the token matches.