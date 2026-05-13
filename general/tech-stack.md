# Tech Stack

This document describes the tech stack of the CySec Platform, and it tries to give explanations for why technologies
have been chosen.

## Java

The project is heavily reliant on Java as it's the main programming language used to develop the platform.
Originally the project was started using Java 8.
Later some dependencies were updated and thus the platform could no longer run on JRE 8 because the dependencies had
dropped support for Java 8.
Ever since, the platform is being run on JRE 11.
However, the platform itself still uses Java 8 (source and target).

In the past there were multiple attempts to upgrade the project to Java 11.
The only real obstacle to upgrading to Java 11 is that some dependencies changed their package names from javax.* to
jakarta.* after Java 9.
To upgrade one would have to change all import statements referring to the old naming convention.
Apart from that there should be no problem in upgrading to Java 11.
In fact, as stated above there were attempts at upgrading and no problems could be observed.
The Java upgrade was never merged though, mainly to be 100% sure that no bugs would be introduced.

## Build Tool

The CySec platform and the CySec platform bridge are both being built using maven.

## Serialization / Deserialization

Coaches are encoded as XML files.
Domain DTOs (questionnaire, questions, answers, attachments) are generated from `questionnaire.xsd` at build time using JAXB.
The generation is owned by the `cysec-platform-bridge` module so platform code and coach code share the same types.
See [JAXB](jaxb) for the build wiring and the architectural rationale.

## Java Web Technologies

At its core the CySec platform is a web application.
The platform makes heavy use of the javax / JAX-RS interface.
Many packages of the Eclipse Jersey / Glassfish family are used in this project.
Here's a selection of infrastructure that is provided by Eclipse Jersey:

- Dependency Injection
- HTTP Server
- HTTP Client
- Servlet container
- MVC Framework
- REST Framework

To serve web content JSP is used.

## Frontend technologies

The web application implemented using JAX-RS servlets serves static HTML which is displayed in the browser.
However, there is some interactivity and dynamic loading of content going on in the frontend.
This is implemented using JQuery 3. The frontend is styled using Bootstrap 5.
