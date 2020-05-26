This page describes everything about all caches.

## Overview

![caches.svg](uploads/6c550e7b7ab9ceef0701a21946fc19eb/caches.svg)

## Cache Abstraction Layer

The Cache Abstraction Layer (CAL) is the public interface of all caches. The CAL manages the [coach cache](#coach-cache) for coach data and [data cache](#data-cache) for user data. The CAL provides all read and write operations globally on the all caches for easy reuse inside the application. The ILibCal is described [here](#ilibcal).

## Coach cache

The coach cache stores ecery [coach](https://gitlab.fhnw.ch/SMESEC/coach_cruiser/-/wikis/home) globally. The coach directory is located by `/var/lib/cysec/coaches`.
The coach coache allows thread-safe read access form outside of the cache.

The following file structure should be used:

```
/var/lib/cysec/coaches/
└── <coach_id>/
    ├── <coach_id>.xml
    ├── <coach_id>_<language>.xml
    └── <sub_coach_id>/
        ├── <sub_coach_id>.xml
        └── <sub_coach_id>_<language>.xml

```

- `coach_id`: This is the id of the coach and should be used as directory name and coach xml file prefix.
- `sub_coach_id`: Same as coach id. The important thing is, that all sub coaches should have a parent attribut inside the xml.
- `language`: Coach language, used for coach translations. Language should be a language code according to ISO 639-1. For more about internationalization, have a look [here](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/wikis/Usage/Coaches#internationalization).

The used coach id, parent id and language are extracted from the xml file. The file names should match, but do not have to. If the correct file names are used, then operations like adding or removing coaches can be done much faster.

If a coach is added to cache, then the cache nows the file location and the used ids. But acoach is not available, if it's added. A coach will be loaded on request, for better memory usage. Keep in mind, if you load a sub coach, then all parent coaches of this coach will be loaded as well, since they are need to load the coach libraries.

### File watcher

The file watcher oberserves the coach directory and all of it's subdirectories. The file watcher detects all modification of the file structure inside the coach directory. Thus to add or remove a coach you must use the file system and the read access is provided by the [CAL](#cache-abstrcation-layer).

#### Add a coach

To add a new coach or upadate an existing one, you simple have to move or copy the coach xml file to the coach directory or one of it's subdirectory. The coach will be added to the coach cache automatically. If the coach is malformed, then the coach will be ignored and wont be available anymore. In this case you should replace the invalid file with the previous one.

For best practice you should add a directory first before adding the coach xml file.

```
$cp ~/<coach_id>.xml /var/lib/cysec/coaches/<coach_id>/<coach_id>.xml
```

#### Remove a coach

To remove an existing coach you simply have to remove the coach xml file. The coach will be removed from the coach cache automatically.

```
$rm /var/lib/cysec/coaches/<coach_id>/<coach_id>.xml
```

#### Add a  directory

To add a new directory to the coach directory or one of it's subdirectories, you can simply create one. The new directory will be observed automatically by the file watcher. You can create subdirectories of subdirectories as well.

```
$makdir /var/lib/cysec/coaches/<coach_id>
```

#### Remove a directory

To remove a subdirectory of the coach directory or one of it's subdirectories, by simply removing the directory, if the directory is empty. If not, then delete the content first. If you remove a directoy with cached coaches inside, then those coaches will be zombie coaches, they still are cached, but not available anymore. The observation of the deleted directory will be canceled automatically.

```
$rm -r /var/lib/cysec/coaches/<coach_id>
```

## Data cache

The data cache stores all user data for each instance and comapny speratly. This means each instance has it's own data cache. The data cache manages all companies, which are registrated inside an instance. Thus the data coach provides thread-safe oprations to add, read and delete companies. The data directory is located on `/var/lib/cysec/data/<instance>`.
Do not change files or directories inside this directory, because this directory is managed by the cache and your changes would be overwritten anyways.

This cache useses following file structure:

```
/var/lib/cysec/data/
└── <instace>/
```

- `instance`: Apllication instance name, given by the war file

### Company cache

Each company cache stores the data of a registered company. This means the company cache manages the users, audits and answers of a company. Thus the company cache provides thread-safe operations to add, read, update and delete users, as well as for the answers and to add and read audit logs. Each company has it's own coach directory with following structure:

```
/var/lib/cysec/data/<instace>/
└── <company_id>/
    ├── users.xml
    ├── audits.xml
    └── <coach_id>/
        ├── <name>.xml
        └── <sub_coach_id>/
            └── <sub_name>.xml
```

- `instance`: Apllication instance name, for more infos have a look [here](#data-cache).
- `company_id`: Company identifier.
- `users.xml`: User file.
- `audits.xml`: Audit log file.
- `coach_id`: Is the directory, which stores all answers files of a coach and sub coach answers directories,
- `name`: Answer file of coach `coach_id`
- `sub_coach_id`: Same as `coach_id`, but it has `coach_id` as parent.
- `sub_name`: Analog to `name` and `coach_id`.

The companies are managed by the data cache, but each company is loaded on request for better memory usage. The answers are loaded on request as well.

It is possible, that multiple answers files exits for the same coache. In this case, the files must be named differently. But in normal case has each coach only one answer file, which is named `default.xml`.

### ILibCal

The [ILibCal](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/blob/master/cysec_bridge/src/main/java/eu/smesec/bridge/ILibCal.java) is the public interface, which provides cache access for a coach library. With this interface, the cache access can be controlled of the coache and prevents unauthorized data access of a [coach library](https://gitlab.fhnw.ch/SMESEC/coach_cruiser/-/wikis/library-framework-module).
