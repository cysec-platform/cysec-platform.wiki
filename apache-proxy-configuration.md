The 000-default-le-ssl.conf file /etc/apache2/sites-enabled needs the below directives to properly forward requests to the Tomcat server.

## Header preservation and Rewrite

```
 SetEnvIfNoCase ORIGIN (.*) ORIGIN=$1
Header always set Access-Control-Allow-Origin "https://wwwtest.smesec.eu"
Header always set Access-Control-Allow-Methods "POST, GET, OPTIONS, DELETE, PUT"
Header always set Access-Control-Allow-Credentials "true"
Header always set Access-Control-Allow-Headers "x-requested-with, Content-Type, origin, authorization, accept, client-security-token"
RewriteEngine On
RewriteCond %{REQUEST_METHOD} OPTIONS
RewriteRule ^(.*)$ $1 [R=200,L,E=HTTP_ORIGIN:%{HTTP:ORIGIN}]
```

## Enable iFrame

```
Header always set X-Frame-Options SAMEORIGIN
Header always append X-Frame-Options "ALLOW-FROM https://dev-framework.smesec.eu/"
```

## Location

```
RequestHeader set X-Forwarded-Proto "https"
RequestHeader set X-Forwarded-Port "443"
RequestHeader unset X-Forwarded-Host
RequestHeader set X-Forwarded-Host "www.myServername.com"
ProxyPreserveHost On

ProxyPass /cysec/ http://localhost:8888/cysec/
ProxyHTMLURLMap http://localhost:8888/cysec/ /cysec/

```

## SSL

```
SSLCertificateFile /etc/letsencrypt/live/wwwtest.smesec.eu/fullchain.pem
SSLCertificateKeyFile /etc/letsencrypt/live/wwwtest.smesec.eu/privkey.pem

Include /etc/letsencrypt/options-ssl-apache.conf

```

## OpenID
In order to protect a location with OIDC authentication, make sure the following directives are set to your environment details. Especially MetaDataURL, ClientSecret and CryptPassPhrase are specific. Explanations to oauth can be found at the official docks: https://auth0.com/docs/scopes/current/oidc-scopes
```
        OIDCProviderMetadataURL https://keycloak.smesec.eu/auth/realms/SMESEC/.well-known/openid-configuration
        OIDCClientID cysec-oauth
        OIDCClientSecret <replaceWithsecret>
        OIDCScope "openid email company profile"
        OIDCRedirectURI https://wwwtest.smesec.eu/cysec-oauth/index.php
        OIDCCryptoPassphrase <replaceWithcryptPassPhrase>
        OIDCRemoteUserClaim preferred_username
        <Location /cysec-eauth/>
                AuthType openid-connect
                Require valid-user
        </Location>
```

Since the framework integration requires a different authentication scheme than the webapp, a second Location was added to refine the AuthType for the specific data API:
```
        <Location /cysec-eauth/api/rest/data/>
                AuthType oauth20
                Require valid-user
        </Location>

        # instructions from Pablo to setup resource server
        OIDCOAuthIntrospectionEndpoint https://keycloak.smesec.eu/auth/realms/SMESEC/protocol/openid-connect/token/introspect
        OIDCOAuthIntrospectionEndpointParams token_type_hint=access_token
```

Those also needed the Intospection directives below the location.

## authentication headers
The cysec.cfgresources file defines the default OAuth header name. These can be overwritten if needed in  `/var/log/cysec/etc/cysec.cfgresources`

**Note: In order to login the username, email, company, firstname and lastname are required. If a request misses one of those parameters the login attempt won't work.**
```
string, cysec_authentication_scheme, Basic, Basic username&password authentication
string, cysec_authentication_property, Authorization, The auth header
string, cysec_header_username, oidc_claim_preferred_username, The OAuth username
string, cysec_header_email, oidc_claim_email, The OAuth email
string, cysec_header_company, oidc_claim_company, The OAuth company
string, cysec_header_firstname, oidc_claim_given_name, The OAuth firstname
string, cysec_header_lastname, oidc_claim_family_name, The OAuth lastname
```
