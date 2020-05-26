# REST

This section describes the REST implementation of the cysec platform.

## External data access

The data enpoint was introduced for providing easy data to external services.

### Get instantiated coaches

To get a list of all instantiated coaches of your company, use the request below.

Request:
```
GET <context>/api/rest/data/coaches
```

Response:
```
[
    "lib-company.default",
    ...
]
```
The response lists all instantiated coaches as fully qualified coach name (fqcn).
Each fqcn consists of it's parent coach ids, it's own coach id and the xml file name, separated through `.`. Each fqcn refers to a *.xml file.

### Get recommendations

To get a list of all recommendations of your company, use the request below.

Request:
```
GET <context>/api/rest/data/recommendations
```

Response:
```
[
    {
        "mvalue": [
            {
                "key": "general",
                "stringValue": "true"
            },
            {
                "key": "image",
                "stringValue": "lib-access-control/eu.smesec.library.access_control.AccessLib/"
            },
            {
                "key": "name",
                "stringValue": "Providing more access than necessary can cause conflict of interest"
            },
            {
                "key": "link",
                "stringValue": "app/coach.jsp?fqcn=lib-access-control.default&question=60"
            },
            {
                "key": "description",
                "stringValue": ""
            },
            {
                "key": "id",
                "stringValue": "LeastAccessPrinciple"
            },
            {
                "key": "order",
                "stringValue": "1"
            }
        ],
        "key": "_cysec.recommended.LeastAccessPrinciple"
    },
    ...
]
```

### Get answers

To get all answers of an instantiated coach (fqcn), send the request below:

Request:
```
GET <context>/api/rest/data/<fqcn>/answers
```
With `fqcn` referring to the coach instance.

Response:
```
[
    {
        "text": "5",
        "qid": "company-q10"
    },
    ...
]
```

### Get rating

To get the rating of an instantiated coach (fqcn), send the request below:

Request:
```
GET <context>/api/rest/data/<fqcn>/rating
```
With `fqcn` referring to the coach instance.

Response:
```
[
    {
        "key": "micro_score",
        "stringValue": "0.0"
    },
    {
        "key": "micro_grade",
        "stringValue": "F"
    }
]
```

The `micro score` and `-grade` are set by each coach.

### Get skills

To get the skills of an instantiated coach (fqcn), send the request below:

Request:
```
GET <context>/api/rest/data/<fqcn>/skills
```
With `fqcn` referring to the coach instance.

Response:
```
[
    {
        "key": "strength",
        "stringValue": "0.0"
    },
    {
        "key": "strengthMax",
        "stringValue": "1.0"
    },
    {
        "key": "knowhow",
        "stringValue": "0.0"
    },
    {
        "key": "knowhowMax",
        "stringValue": "1.0"
    },
    {
        "key": "endurance",
        "stringValue": "6"
    },
    {
        "key": "uu",
        "stringValue": "0.0"
    },
    {
        "key": "uuMax",
        "stringValue": "1.0"
    }
]
```

* `strength` is the current strength, with `0 <= strength <= strengthMax`
* `strengthMax` is the maximum possible strength
* `knowhow` is the current knowhow, with `0 <= knowhow <= knowhowMax`
* `knowhowMax` is the maximum possible knowhow
* `endurance` is the current endurance in percent
* `uu` is the current score of the university of utrecht, with `0 <= uu <= uuMax`
* `uuMax` is he maximum possible score of the university of utrecht

Those values are set by each coach

<!--
## SignUp
## Companies
## Users
## Dashboard
## Coaches
## Data
## Badges
## Admin
## Replica
-->