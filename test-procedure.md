# A list of checks to run through to verify system functionality

## Prerequisites
- Delete all coaches
- Pull from dev

# Actions
- Deploy company coach - assert default.xml created
- Deploy Backup coach
- Click q10 of Backup coach - Assert new badge "Beginnings"
- Click q20 - assert new questions pop in
- Click q30o1 - assert new Recommendation
- Click q30o2 - assert disappeared recommendation
- Assert score 150
- Assert knowledge 3
- Assert score display in coach
- Assert checked values visible in company/default.xml and backup/default.xml
- Note values, restart tomcat, verify same values displayed
- Resume backup coach - assert answered questions still checked