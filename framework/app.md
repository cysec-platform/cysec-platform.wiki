# Frontend

The Frontend (web application) is part of backend and vica-versa. This documentation ddescribes the sources under `<instance>/app`. For the endpoints and classes of `<instance>/api` click [here](framework/api).

## Filters

Each request of `<instance>/api` is filtered by the [AppFilter](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/blob/master/cysec_backend/src/main/java/eu/smesec/platform/auth/AppFilter.java), wich is annoted with `@WebFilter`. The app filter makes a request to `<instance>/api/rest/login` to valiate the user credentails with the [API Filters](framework/api/filters).

## Sources

All sources are located under `src/main/webapp`. All webapp pages are listed below:

- [admin](usage/admin): Admin page
- [app](usage/dashboard): Dashboard page
  - [coach](usage/coach): Coach page
  - [users](usage/users): User managemant page
  - [badges](usage/dashboard#latest-achievements): Badge overview page
- error: Error pages
- public: Public sources
  - [sign up](usage/registration): Sign-up form

## Tags

All tags are located under `src/main/webapp/WEB-INF/tags`. We use only the [layout](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/blob/dev/cysec_backend/src/main/webapp/WEB-INF/tags/layout.tag) tag as a global layout for the web pages.

## Templates

All templates are located under `src/main/webapp/WEB-INF/templates`. As templates we use only template headers:

- [admin](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/blob/dev/cysec_backend/src/main/webapp/WEB-INF/templates/header/admin.jsp): Header for all admin pages.
- [cysec](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/blob/dev/cysec_backend/src/main/webapp/WEB-INF/templates/header/cysec.jsp): Header for all platform pages.
- [smesec](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/blob/dev/cysec_backend/src/main/webapp/WEB-INF/templates/header/smesec.jsp): Header for all public pages, like error pages.