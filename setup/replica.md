Replica is a technique to synchronize files of the same company between two server instances.

# Overview

![Replica.svg](uploads/f1bc8599a770e30a1273efe8beafbd2a/Replica.svg)

# Usage

This section describes how to use the replica technique.

## Setup

**Slave**

1. Create your company using the public signup form if it not exists.
2. Navigate to user page and copy the replica token. Do not share this token, it will be used for authentication.

**master**

3. Insert two new entries into your `*.conf` config file:
    * `cysec_replica_host = http://<host>:<port>/<context>` This value must refer to the slave server instance.
    * `cysec_replica_token = <company>/<replica_token>` Insert here your company id and the copied replica token.

## Init

To clone your company from *slave* into *master* send a request to *master* using the admin authentication:
```
POST /sync/clone/<company>
```
This request will mark your company as read-only on *slave*.
Thus only read queries can complete on *slave*.
You are now ready to work on *master*.

## Push

To synchronize a file from *master* to *slave* send a request to *master* using the user authentication: 
```
POST /sync/push/<path>
```
With `path` as relative file path to your company directory.
This request will create the file if it not exists on *slave*
or replace the existing file on *slave*, even your company is marked as read-only on *slave*.
This is the only method to write into your read-only company directory on *slave*.
The `replica_token` and `readonly` files cannot be pushed.

## Pull

To synchronize a file from *slave* to *master* send a request to *master* using the user authentication:
```
POST /sync/pull/<path>
```
With `path` as relative file path to your company directory.
This request will create the file if it not exists on *master*
or throw an error if the file already exists.
The `replica_token` and `readonly` files cannot be pulled.