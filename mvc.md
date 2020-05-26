This page explains how the platform implements the MVC pattern.

## Model
Cysec uses XML to model domain entities and generates java classes using JAXB. As both the platform and the coaches need the java classes, the platform holds the definition file and bindings in its resources folder.

Generating classes should be part of the build process using the jaxb2:generate goal. This will create the code in target/generated-sources which is on the classpath.

More about persistance of the model in the [Cache section](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/wikis/cache).

## View
Traditionally, Java web applications use JSP to render view templates. This project is no exception from the rule. Jersey doesn't support MVC out of the box thus, it needs the org.glassfish.jersey.ext.jersey-mvc-jsp dependency. The following two lines add the actual functionality to the application. Note that JSP_TEMPLATE_HOME is a static variable to "/WEB-INF/classes/templates".
```
register(JspMvcFeature.class);
property(JspMvcFeature.TEMPLATE_BASE_PATH, JSP_TEMPLATE_HOME);
```

The template files reside in the templates folder inside resources.
![image](uploads/819d35e44e34b303af3a620a1e739a47/image.png)

Before the template can be rendered, the data needs to be constructed. In essence, this is a simple Map<String, Object> that jstl can easily access.
```
BadgeMsg msg = new BadgeMsg(locale, badges.size());
Map<String, Object> model = new HashMap<>();
model.put("msg", msg.getMessages());
model.put("badges", badges);
```

That way, an API endpoint can return rendered templates by creating a new Viewable with the template and model:
new Viewable("/all_badges", model)

### internationalization
The Cysec user interface supports display of multiple languages in terms of i18n.

Every user may define the preferred language by changing the locale value from english in user management. If the user logged in through Keycloak, the platform tries to extract the locale from the headers. If none is present it falls back to english (default).

The jsp files use special tags to mark a string that should be replacable by language: ${it.msg.users}

On the controller side, all messages available on the template must be added to the msgs namespace:

```
UsersMsg msg = new UsersMsg(locale, users.size());
Map<String, Object> model = new HashMap<>();
model.put("msg", msg.getMessages());
model.put("users", users);
model.put("locales", Arrays.asList("en", "de"));
model.put("locks", Locks.values());
```

The UsersMsg class derives the helper class Message which is responsible to load the correct message bundle for the given locale

```
i18n = I18nFactory.getI18n(getClass(), "Messages", locale1 != null ? locale1: Locale.ENGLISH);
```

To add a new language, create a new .po file in the resources/po folder with the appropriate translations for the labels.

```
#: AdminAuditsMsg.java:9
#, fuzzy
msgid "user"
msgstr "Benutzer hinzufügen"
```

Afterwards, run the gettext:merge goal to compile the files. This is also required when launching the platform for the first time. If this step is missed, the server will complain on startup.

## Controller
Rest controller for every endpoint, business logic 
The ApplicationConfig base class defines "api" as a prefix for all controllers. By default, a controller allows all requests. If a resource should be protected by one of the authentication strategies, use the @Secured annotation on the class. See more information about security on the [authentication sect](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/wikis/authfilter)

```
@Secured
@DenyAll
@Path("rest/badges")
public class Badges {
```