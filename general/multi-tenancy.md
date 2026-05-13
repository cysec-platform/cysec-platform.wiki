# Multi-tenancy

The CySec platform is multi-tenant at **two independent layers**. Conflating them is the most common source of confusion, so it's worth getting the model straight before reading any of the operational pages.

# Overview

- **Instances** are the server-level tenant. One Tomcat process can host several deployments of the platform — each as its own WAR with its own URL prefix, its own configuration, its own data root, and its own authentication scheme.
- **Companies** are the application-level tenant. Within a single instance, many organisations can sign up; each gets a self-contained dataset (users, audits, answers, replica token) and never sees data from another company.

The two layers compose: every piece of user data lives at *some* `(instance, company)` coordinate. Most application code treats them this way — caches, paths, and auth tokens are all keyed by both.

# The two layers at a glance

| Layer    | Unit             | Identity comes from        | Config scope        | Data path                       | Auth scope         |
|----------|------------------|----------------------------|---------------------|---------------------------------|--------------------|
| Instance | A deployed WAR   | Servlet context path       | `[<instance>]` section in `cysec.conf` (with `[default]` fallback) | `data/<instance>/`              | Admin users        |
| Company  | A registered org | Authenticated user → company link | none — runtime only | `data/<instance>/<companyId>/` | Normal users       |

# Layer 1: instances

Each instance is a WAR deployed under its own Tomcat context. The context path *is* the instance name: `stage.war` becomes the `stage` instance, `cysec-eauth.war` becomes `cysec-eauth`, and so on. Instances are independent in every way that matters — separate config section, separate data directory, separate admin credentials, and (typically) separate auth method. See [Architecture](architecture) for the deployment diagram and the canonical `stage` vs `cysec-eauth` example.

# Layer 2: companies

A company is created when somebody fills in the public sign-up form on an instance. From that point on the company has its own users, its own audit log, its own coach answers, and its own replica token. Users belong to exactly one company on exactly one instance — there is no global user directory and no cross-company group membership.

# Identity resolution per request

Both tenant identities are resolved fresh on every request:

```
1. Container routes the request by URL prefix
        →  ServletContext.getContextPath().substring(1)  yields the instance name

2. Auth filter runs an auth strategy (basic / header-proxy / replica token)
        →  on success, sets ServletContext attributes:
              "company" = <companyId>
              "user"    = <username>
              "locale"  = <locale>

3. Endpoint reads context.getAttribute("company") and passes companyId
   explicitly to every CacheAbstractionLayer call.
```

There is no thread-local tenant context and no AOP-style scoping — endpoints carry the `companyId` by hand. That keeps the call graph easy to follow but means **the isolation is only as good as the discipline of the endpoint code** (see [Limitations](#limitations-and-non-goals)).

# Configuration: `[instance]` with `[default]` fallback

`cysec.conf` is INI-style. Each key is looked up first in the instance's own section, then in `[default]`, then falls back to a hardcoded default:

```
[default]
cysec_base_path = /var/lib/cysec/
cysec_data_path = /var/lib/cysec/data/

[cysec-eauth]
cysec_admin_users     = nic claudio
cysec_admin_passwords = somePassword
```

This lets you share most settings across instances and override only what differs (typically: auth headers, admin users, replica endpoints). The full key list is on [Configuration](configuration).

# Data isolation on disk

```
data/
└── <instance>/
    └── <companyId>/
        ├── users.xml
        ├── audits.xml
        ├── replica_token
        └── <coachId>/
            └── default.xml
```

The `<instance>` segment is the same string as the Tomcat context path. The `<companyId>` segment is generated at sign-up. Both are filesystem paths — no database is involved. See [File System](file-system) for the full tree.

# Caching is scoped to both layers

The Cache Abstraction Layer (CAL) is the only component that touches `data/`. Each instance constructs its own CAL pointing at its own `data/<instance>/` root, and every CAL method takes `companyId` as an explicit argument. Cross-company queries do not exist as an API — if you wanted one, you would have to enumerate companies and aggregate yourself. See [Cache](cache).

# Cross-layer interactions

Two features deliberately cross layer boundaries:

- **Admin users are instance-scoped.** `cysec_admin_prefix`, `cysec_admin_users` and `cysec_admin_passwords` live in the instance's config section. An admin authenticated on `stage` has no privileges on `cysec-eauth` — they are different keysets.
- **Replicas cross instances.** The replica mechanism moves a single company's data between two instances using a per-company token. This is the only built-in way to share data across instances, and it is operator-driven. See [Replica](replica).

# Limitations and non-goals

Multi-tenant isolation in CySec is enforced **in application code**, not by the runtime:

- Instances share a JVM and a Tomcat process. There is no per-instance sandbox.
- Companies share a JVM, a CAL, and a filesystem. There is no row-level security backstop or per-company process; isolation comes from every CAL call carrying a `companyId`.
- Coach libraries run inside the platform's classloader. A buggy or malicious coach can in principle reach beyond its company's data.

In practice this is fine for the project's threat model — every deployment is operated by trusted staff and every coach is reviewed before being installed. But it is worth being explicit: "multi-tenant" here means *the data model supports multiple tenants*, not *the runtime enforces a security boundary between them*. Treat the boundary as a correctness constraint on platform code, not as a defence against compromised tenants.
