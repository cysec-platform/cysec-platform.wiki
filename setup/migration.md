This page points out some importants thing to consider when running a migration of a new cysec version.

## prerequisits
Before you start installing a new version of cysec, either via packages or manually, make sure to stop the tomcat service. In addition, use a separate terminal to tail -f the catalina.out log file, as there you'll see logs from Tomcat as well as the application. If you run into an error that concerns the server and not the container, you won't miss vital messages such as Low memory, etc.

```
service tomcat8 stop
```

This is important, if data formats or model changes have occured. Cysec runs scheduled tasks in the background such as writing cached data to files. If you change contents of data files those changes might be overwritten.
For developers: To install Patches and minor or backwards-compatible changes, you can simply redeploy the application.

```
cp cysec.war /var/lib/tomcat8/webapps
```

## migrate
To install a new version you simply follow the same steps as given in [installation]

## post steps
Don't forget to start tomcat again. You might also want verify the functionality of the most vital features to make sure it works properly. [Test procedures](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/wikis/Test-procedure) provides some core points.