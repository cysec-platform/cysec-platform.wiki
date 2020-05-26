# Welcome

Welcome to the Cysec Platform documentation.

The cysec platform is a web application to provide coaches. Coaches are smart questionnaires for all types of organizations. Please read the documentation about the [coaches](https://gitlab.fhnw.ch/SMESEC/coach_cruiser/-/wikis/home) first.

# Architecture

First we take a look about the architecture of the Cysec platform.

![cysec_architecture.svg](uploads/0a59f42f860d31200e023c7c8a99b571/cysec_architecture.svg)

The violet area represents the server machine itself. On a server machine, multiple instances (blue area) of the platform can be installed. Each instance contains some filters (red) and the API (backend, yellow) and App (Web application, green) of the platform.

The platform is written in Java 8 and uses Tomcat 9. Each instance is installed as a war file. This means in the architecture above, two war files are present: `stage.war` and `cysec-eauth.war`. The difference between those two instances is, that they uses different authentication methods:
- `stage` uses basic authentication
- `cysec-eauth` requires open-id connect authentication of *Keycloak*. The Apache Proxy handles the redirection and header validation.

In this documentation we will explain how to install and configure the platofrm, how to use the web application and how the platform works.

# Content

- Setup
  - [Installation](setup/installation)
  - [Configuration](setup/configuration)
  - [Internationalization](setup/i18n)
  - [Replica](setup/replica)
- Usage
  - [Registration](usage/registration)
  - [Dashboard](usage/dashboard)
  - [Coach](usage/coach)
  - [Users](usage/users)
  - [Admin](usage/admin)
- Framework
  - [Overview](framework/overview)
  - [API](framework/api)
    - [REST](framework/api/rest)
    - [Filters](framework/api/filters)
    - [Cache](framework/api/cache)
  - [App](framework/app)