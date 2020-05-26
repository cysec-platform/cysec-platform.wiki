This page describes the structure of the project and how the servlet is configured.

The platform consists of two modules: backend and bridge.
The backend contains all endpoints, authentication and cache. The bridge contains the interfaces required by the coaches, as well as the declared exceptions.

![image](uploads/b75360721d9e0e1ddd2fe9218fb6487d/image.png)

## Platform
![image](uploads/8eff4457e60c6b1d5035711a5427b014/image.png)

## Webapp
![image](uploads/db5855e853b676019a2688fb9f10d48b/image.png)

## servlet
The application consists of one servlet that registers the api/* scope to the ApplicationConfig class. This class in turn scans the "eu.smesec.platform" package for components, such as @Service, @Provier or @Path. The WEB-INF.xml file also contains the filter mapping, more about this in (authentication section)[https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/wikis/authfilter].