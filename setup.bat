@echo off
mkdir StudentSphere\src\main\java\com\studentsphere\dao
mkdir StudentSphere\src\main\java\com\studentsphere\model
mkdir StudentSphere\src\main\java\com\studentsphere\servlet
mkdir StudentSphere\src\main\java\com\studentsphere\util
mkdir StudentSphere\src\main\webapp\WEB-INF
mkdir StudentSphere\src\main\webapp\assets\css
mkdir StudentSphere\src\main\webapp\assets\js
mkdir StudentSphere\database

type nul > StudentSphere\pom.xml
type nul > StudentSphere\database\schema.sql
type nul > StudentSphere\src\main\webapp\index.jsp
type nul > StudentSphere\src\main\webapp\resources.jsp
type nul > StudentSphere\src\main\webapp\hostels.jsp
echo StudentSphere folder structure created!
pause
