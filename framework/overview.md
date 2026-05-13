This chapter is about the framework of the cysec platform.

# Architecture

![platform_architecture.svg](uploads/e2dd0c8c6e555d518ae38861e4758c0d/platform_architecture.svg)

Following core components will be explained in separat pages:

- [Filters](framework/filters): Request filters, checking authentication and sets requests specific variables.
- [API](framework/api): Backend of the platform. Contains data cache and buissness logic. The backend has the path:
```
<instance>/api
```
- [Frontend](framework/frontend): Frontend of the platform. The frontend has the path:
```
<instance>/app
```

# Project structure

The Cysec platform project contains two modules:

- `cysec_backend`: Platform module.
  - `src/main/java/eu/smesec/platform`: Backend sources.
  - `src/main/webapp`: Frontend sources.
- `cysec_bridge`: Shared module between [API](framework/api) and coach implementations. This module contains all data structures, defined by the [XSD and generated via JAXB](jaxb), and the [coach library interface](coach-interface).

