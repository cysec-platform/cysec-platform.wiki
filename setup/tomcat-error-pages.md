First, configure Tomcat to use custom error pages

```
vi /var/lib/tomcat8/conf/web.xml

    <!-- Custom error pages for cysec -->
    <error-page>
            <error-code>400</error-code>
            <location>/error/400.jsp</location>
    </error-page>

    <error-page>
            <error-code>401</error-code>
            <location>/error/401.jsp</location>
    </error-page>
    <error-page>
            <error-code>404</error-code>
            <location>/error/404.jsp</location>
    </error-page>
    <error-page>
            <error-code>403</error-code>
            <location>/error/403.jsp</location>
    </error-page>
    <error-page>
            <error-code>500</error-code>
            <location>/error/500.jsp</location>
    </error-page>
```

Second, add error pages to the web app. Either copy directly to /var/lib/tomcat8/webapps/<context>/ or add the files to git in the /app/ subfolder.
Note: Replace <context> with the name of the war file that is going to be copied into the webapps folder.
{{image.png}}

Third, restart tomcat for changes to take effect.
``` service tomcat8 restart```