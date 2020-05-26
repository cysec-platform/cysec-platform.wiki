This page explains the used file structure of the platform

# File structure

The platform uses fallowing file structure to organize it's data.
```
/var/lib/cysec/ <- application root dir
├── coaches/
├── data/
├── etc/
└── logs/
```
Each directory will be explained in detail below.

## Coaches dir

This directory contains all installed coaches on this platform.
Each coach has it's own directory and content xml file.
```
/var/lib/cysec/coaches/
└── lib-company/
    └── lib-company.xml
```
The coach `lib-company` has it's own coach directory as mentioned before.
Inside this coach directory is the `lib-company.xml` file, which contains the questions and attachments of the coach.

A directory is used, just in case a coach contains some suboaches. In that case, the coach directory contains some more subdirectories.
```
/var/lib/cysec/coaches/
└── lib-company/
    ├── lib-company.xml
    └── lib-user-training/
        └── lib-user-training.xml
```
So the coach `lib-company` has now a subcoach `lib-user-training`.

## Data dir

The data directory stores the user data, while they interact with the platform.
The file structure looks as fallows.
```
/var/lib/cysec/data/
└── cysec-eauth/
    └── snake_oil/
        ├── users.xml
        ├── audits.xml
        ├── replica_token
        └── lib-company/
            └── default.xml
```
`cysec-eauth` is the used name of a running instance and `snake_oil` a comapny of this instance.
In the comapny directory is the user, audits and replica token file present.
The user file `users.xml` contains information about all registrated users of this company.
The audits file `audits.xml` logs all user actions.
The token file `replica_token` contains the replika key of this company.
To learn more about replica, click [here](Setup/Replica).
Each answered coach is stored in a coach directory, like `lib-company` inside the company directory.
In this coach directory is the answer file `default.xml` saved.

Subcoach are answered like normal coaches and are saved in the corresponding directory.
```
/var/lib/cysec/data/
└── cysec-eauth/
    └── snake_oil/
        ├── users.xml
        ├── audits.xml
        ├── replica_token
        └── lib-company/
            ├── default.xml
            └── lib-user-training/
                └── default.xml
```
The subcoach `lib-user-training` is now answered.

It is possible the have multiple answer files of a single subcoach.
In this case, they must have different filenames of course.

**WARNING: Do not edit these files manually!**

## Configuration dir

## Log dir


