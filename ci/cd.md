Upon commits on dev, Jenkins triggers a build process

Upon merge requests on integrate, Gitlab triggers Jenkins pipeline that runs tests and deploys war files.

We used GitLab and Git plugin to setup the Gitlab-Jenkins mechanism.

The jenkins user needs to be in the "smesec tomcat8" groups in order to have the necessary priviledges to copy to the /var/lib/tomcat8/webapps directory.

# Prerequisits
Install package gettext:
```
apt-get install gettext
```

# Configure Jenkins server
Install the following plugins:
1. GitLab hook plugin
2. GitLab plugin
3. Git plugin

### Create API token
Login to Gitlab and go to profile->access token
https://gitlab.fhnw.ch/profile/personal_access_tokens

Chen go to Jenkins and add the new API token as follows:
source:https://docs.gitlab.com/ee/integration/jenkins.html
Add new credentials in Jenkins gitlab plugin configuration. This will make it possible to report the build status back to gitlab.
![image](uploads/6e6e9cdcadd6001e702c9326878b8f47/image.png)

Also go to Manage Jenkins -> Configure System and scroll down to the ‘GitLab’ section.
![image](uploads/c5a6763a51de6db9e1f068039f56d6ef/image.png)

Make sure test connection works
![image](uploads/5b43543ce97888887f5059210cc8db16/image.png)

Note: This only reports the results of builds back to gitlab to show nice bades. The next section will cover setting up the webhooks to initiate builds from gitlab.

### Configuring global authentication
Note: Without a dedicated user, the configuration for the webhook calling a pipeline didn't work. Some articles suggest to use a secret token in the Jenkins SCM section, however, the Jenkins pipeline doesn't have an SCM section. using a separate user proved easiest to configure.

[source](https://github.com/jenkinsci/gitlab-plugin)
Create a user in Jenkins which has, at a minimum, Job/Build permissions
Log in as that user (this is required even if you are a Jenkins admin user), then click on the user's name in the top right corner of the page
Click 'Configure,' then 'Show API Token...', and note/copy the User ID and API Token
In GitLab, when you create webhooks to trigger Jenkins jobs, use this format for the URL and do not enter anything for 'Secret Token': http://USERID:APITOKEN@JENKINS_URL/project/YOUR_JOB
After you add the webhook, click the 'Test' button, and it should succeed

# Setup Jenkins job
Configure a basic Jenkins project.
https://medium.com/@teeks99/continuous-integration-with-jenkins-and-gitlab-fa770c62e88a

Make sure to include maven goals in build:
![image](uploads/5657ffba35fe011d6d6d33bb6c227e08/image.png)

The Gitlab API is automatically selected.
![image](uploads/90d6d6aa554995d92d4bc8e56c511baf/image.png)

Fields entered according to information from https://medium.com/@teeks99/continuous-integration-with-jenkins-and-gitlab-fa770c62e88a
![image](uploads/42d82fbaccbaf04d2ecfd8ececb31b61/image.png)

Default settings in the build trigger. URL is automatically filled in
![image](uploads/ba06483c9765df2c5e95516ff6817f04/image.png)

Add publish status to post-build step
![image](uploads/d5cfa05b31bb35c1d4c66ffd31d3ccc3/image.png)

# Jenkins pipeline
The UI for pipelines looks slightly different
![image](uploads/8d1c43bdee05a6b49003bf078d2083d5/image.png)

Build trigger
![image](uploads/917408d9ad9630d56ddd79209078bc52/image.png)

Advanced & Pipeline
![image](uploads/79b88a424635149c68d40a08d06e58d0/image.png)

# Configure Gitlab project
In Settings->Integrations->Jenkins CI Setup a webhook for each build that is supposed to be started.
Add the URL in the pattern "https://<user>:<token>@wwwtest.smesec.eu/jenkins/project/<job>"
You can extract the token when you log in to Jenkins with the user create in "Global Configuration".

![image](uploads/a7834f0c8779d3ad45b5da5836f3ade0/image.png)

Should now be displayed with green dot
![image](uploads/19128d696ce25f4acaf05ffea3650191/image.png)

## Only merge when build succeeds
Lastly, to allow merges only if builds suceed, go to the projects settings page and expand the "Merge Request" section. Check the checkbox "only merge after pipeline suceeds".

![image](uploads/dd0ea5e24bd6ba74855f54813cc47a41/image.png)