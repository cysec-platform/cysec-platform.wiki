Replica is the platform's way to move a single company's data between two instances and keep it in sync afterwards.

# Overview

A typical deployment runs two instances:

- a **slave**, usually public-facing, where companies register themselves through the signup form,
- a **master**, usually internal, where the operators actually work with that company's data.

The slave is where a company is *created*. The master *takes over* the company by cloning its data archive once, after which the slave is frozen as a read-only backup. From then on, the master is the source of truth and individual files can be pushed back to (or pulled from) the slave on demand.

Synchronization is **per-file** and **operator-driven**. There is no background process, no conflict resolution, and no automatic catch-up — files move only when an operator hits the corresponding endpoint on the master.

![Replica.svg](uploads/f1bc8599a770e30a1273efe8beafbd2a/Replica.svg)

> The URL labels in the diagram (`/sync/...`, `/replica/...`) are pre-rename. See [Operations](#operations) for the current paths.

# Setup

## On the slave

1. Register the company through the public signup form.
2. Log in as a user of that company, open the user page and copy the **Replica Token**. The token authenticates the master against the slave for this one company — treat it like a password.

The token is generated at company creation and stored in `replica_token` inside the company's data directory (see [File System](file-system)).

## On the master

Add two entries to the instance's section in `cysec.conf`:

```
cysec_replica_host  = http://<slave-host>:<port>/<context>
cysec_replica_token = <companyId>/<token>
```

- `cysec_replica_host` is the base URL of the slave, including its servlet context.
- `cysec_replica_token` is a **space-separated** list of `companyId/token` pairs. One master can hold replicas of several companies; add one entry per company.

# Operations

All three operator-facing endpoints live on the master and require **admin** authentication on the master itself. The slave is never called directly by a human — the master signs its outgoing requests with the `x-cysec-replica-token` header derived from `cysec_replica_token` (see [Inter-instance authentication](#inter-instance-authentication)).

## Clone

```
POST /api/replica/master/clone/{companyId}
```

Master downloads a zip archive of the company from the slave, unpacks it locally, and the slave marks its own copy of the company as read-only. Run this exactly once per company, after [Setup](#setup) is complete.

## Push

```
POST /api/replica/master/push/{path}
```

Master uploads a single file (relative to the company directory) to the slave. **The slave refuses to overwrite existing files** — push only ever creates new files on the slave. This protects the frozen slave copy from being silently changed.

## Pull

```
POST /api/replica/master/pull/{path}
```

Master downloads a single file from the slave and **overwrites** the master's local copy. Useful when something was changed on the slave before it was frozen and the master needs to catch up.

# Inter-instance authentication

The master authenticates itself to the slave with the `x-cysec-replica-token` HTTP header, value `<companyId>/<token>`. The slave's replica filter looks the token up in its own `replica_token` file for that company and accepts the request only if they match.

Operators do not set this header by hand — the master reads `cysec_replica_token` from its config and attaches the header automatically.

# Read-only mode

When a company is cloned, the slave creates an empty marker file `readonly` in the company directory. While that file is present:

- user-driven writes (answering questions, editing users, …) are rejected on the slave,
- file synchronization (`/api/replica/slave/file/...`) continues to work — that is how push/pull keep the frozen copy reachable.

There is no API to clear the flag. To re-enable writes on the slave, delete the `readonly` file from the company directory manually.

# On disk

Two files in each company directory are relevant to replica:

```
data/
└── <instance>/
    └── <companyId>/
        ├── replica_token   <- per-company secret used for auth
        └── readonly        <- empty marker; present means the company is read-only
```

See [File System](file-system) for the full layout. Do not edit either file at runtime on a running instance.
