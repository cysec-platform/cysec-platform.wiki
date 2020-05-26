This page describes the automated deployment pipeline.

## Legacy CI/CD
Before the multibranch pipeline, regular Jenkins projects did the whole deployment, see (CI/CD) [https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/wikis/CI/CD]. While multibranch pipeline obsoleted the old appraoch, it is still helpful to understand how Jenkins works.


## Jenkins pipeline
Meanwhile, both the cysec platform and coaches run with Jenkinsfiles in a multi-branch setup.

coaches: https://wwwtest.smesec.eu/jenkins/job/cysec_cruiser(new)/
platform: https://wwwtest.smesec.eu/jenkins/job/CySeC-multibranch/

the dev and integration branch of the platform automatically deploy to stage and cysec-eauth instance on wwwtest.smesec.eu.
