# Backend

The backend of the Cysec Platform provides data management and handles the buissness logic.
The backend is deployed together with the frontend as a war file, defined by the [pom](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/blob/master/cysec_backend/pom.xml) file.

This means the backend is part of the web application and vica-versa. This documentation ddescribes the endpoints under `<instance>/api` and the related classes. For the sources of `<instance>/app` click [here](framework/frontend).

## Config

The backend uses [Jersey2]() as REST framework. The configuration is done in the classes:

- `ApplicationConfig`: Initializes the platform according to the Platform configuration and registers all jersey features.
- `CysecBinder`: Configures all singletons for global access. A singlton is a class, which is notated with `@Singleton` and is only instantiated once.
- `CysecListener`: Allows methods after the startup of the application or before shutting down the application. Before the shtudown, all threads are canceled, which are inside the the thread manager.

## Rest

To read the documentation of the REST implementation, read [this page](framework/api/rest)

## Data

The backend manages all data of the coaches and all company related data.
The data structures are described by the [xsd](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/blob/master/cysec_bridge/src/main/resources/questionnaire.xsd) and the data itself is managed by the [cache](framework/api/cache).

