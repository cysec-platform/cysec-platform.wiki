# Welcome

Welcome to the Cysec Platform documentation.

This page is the entry point to the documentation.
If you are new to the project, read this page carefully.
This page explains what the CySec platform is and what features it supports.

## What is the CySec Platform?

At its core, the CySec Platform is a web-based software that can display questionnaires to users.
The users can answer questions in the questionnaire and based on the answers questions can be dynamically shown or hidden.
When the user is done with answering the questions, they can view a summary page that summarizes the answers and might include an analysis of the given answers.
What exactly is shown on the summary page depends on the coach that is being (questionnaire) being run.

The platform can load questionnaire from so called "flatified" coach files.
All questionnaires known to the platform are displayed on the dashboard of the application.
There, the user has the chance to start or continue answering questions of a certain questionnaire.

The questionnaire itself can be about anything imaginable.
In practice the CySec platform is primarily used for IT-security related topics.

## Questionnaires

The questionnaire consist of a set of questions that is displayed to the user sequentially.
At the bottom of the page there's a pagination that shows all questions in the coach.
Additionally, the pagination displays a special icon for the current question so the user can orient itself.
Next to the pagination there's a next button which redirects the user to the next question when clicked.
Internally, every time a user answers a question the coach logic is being run which can lead to new questions being shown.
This way the questionnaire is dynamic.
Only questions that are relevant for the user are shown to the user, making the experience of going through the questionnaire less daunting.
There are different types of questions.
For example there's simple yes/no questions.
Then there's questions with multiple answer options which only allow one answer.
Similar to that there's a question type that allow many answers.
There is a question type that allows free text entry for the answer.
Another important question type that doesn't necessarily ask a question but merely displays an informative text to the user.
This question type can be used to guide the user through the questionnaire or give additional context which might it make easier for the user to answer the questions.

## Multi-tenant company system

The CySec Platform was conceived to be a multi-tenant software.
One installation of the software can be used by multiple organisations.
This concept is called "companies".
Each company is completely separate from other companies.
For example coaches and their progress are separate.

## User Administration

There is a user administration page in the platform.
It can be used to create and edit users.

## Admin Page

There is an admin page.
To view the admin page you need a special admin login.
The admin page can be used to inspect the audit logs of a company.

## Replication System

TODO: Research and Document this
