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

## Coach resources

Coaches package assets — images, stylesheets, JSP fragments — alongside their questions inside the coach XML. The platform exposes a generic endpoint to fetch (or render) those assets from a running instance:

Request:
```
GET <context>/api/rest/resources/<coachId>/<libraryId>/<path>
```

- `<coachId>` is the id of the coach the asset belongs to.
- `<libraryId>` is the fully qualified class name of that coach's `CoachLibrary` (the value declared in the coach XML's `<library>` element).
- `<path>` is the resource path relative to that library's resource root, and may contain multiple segments (e.g. `assets/images/logo.png`).

The endpoint returns the asset bytes with a content type guessed from the file extension. As a special case, requests ending in `.jsp` are rendered server-side using the model returned by the coach's `CoachLibrary.getJspModel(...)` — this is how a coach can ship its own summary or detail pages.

### The `[smesec_instance]` placeholder

Question instructions often embed `<img>` tags or other links pointing back at coach resources, but the absolute URL depends on the webapp context path the platform is mounted at, which is configurable. The platform therefore substitutes the literal string `[smesec_instance]` in instruction text with the current context path at render time:

```xml
<instruction>
  <text>
    &lt;img src="[smesec_instance]/api/rest/resources/COACH_ID/LIBRARY_FQCN/assets/images/diagram.png"&gt;
  </text>
</instruction>
```

Use the placeholder rather than hard-coding a context (`/cysec/...`) so the same coach XML works on any instance regardless of how it is mounted.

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