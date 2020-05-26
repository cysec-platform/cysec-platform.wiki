At time of writing, efforts were in progress to provide cysec artifacts from a repository. In addition to the packages, a docker file was also work in progress mainly though for development. For someone with only access to the war file, these steps help to setup the required folders for cysec manually.

## Manual installation
CySec expects the following directory layout to work with. Make sure that the tomcat user is owner/group or grant read/write by other means.
```
coach/
data/
|----instance1/
|----instance2/
etc/
log/
```

By default, Cysec will look for this folder structure in /var/lib/. If your folder names vary from the ones above, make sure to create a new config section in the etc/cysec.conf file. Note that the name between the brackets must be same as the application context. That is, the same name of the folder in tomcat/webapps folder.
```
[my-instance]
cysec_data_path = data/
cysec_coach_path = coach/
cysec_log_path = log
```

## Installation by packages
Installation by packages is straightforward:
1. Add repo to sources list
2. Update packages
3. Install packages

```
echo "deb [arch=all] http://www.smesec.eu/repo/dev/ wheezy main" |sudo tee /etc/apt/sources.list.d/smesec.list
wget -O- http://www.smesec.eu/repo/dev/repokey.gpg.key |sudo apt-key add -
apt update && sudo apt install cysec cysec-core cysec-coach-smesec
```

## Installation by docker (development only)
Similarly, docker deployment takes over setting up folders, downloading packages, etc.
If you are added to the docker repository of cysec, follow the below steps
1. Login to dockerhub: `docker login`
2. Pull the image: `docker pull mgwerder/cysec_testplatform`
3. create a volume for persistence: `docker volume create cysec`
4. Run the container: `docker run -p 8080:8080/tcp -v cysec:/var/lib/cysec mgwerder/cysec_testplatform`
If necessary you can attach a terminal to the container using: docker exec -it <container_name> /bin/bash (replace container_name with the generated name of the container)

Note: You have to install the cysec coaches manually by running apt-get install cysec-coach. Otherwise the platform can't register new companies (https://trello.com/c/mjyAzWTF).

For more information, see the smesec infrastructure repository https://gitlab.fhnw.ch/SMESEC/smesec_infrastructure.

## Coach installation

To add a coach to the platform, please follow the instuctions [here](https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/-/wikis/framework/cache#add-a-coach).

The installer adds the `Company` coach per default. This is the first coach and have to be installed, if not, then the platform will not work. So please make sure the Coach `lib-company.xml` is present in the coach directory. If the file is not present, then you have to add the file manually.
