#!/usr/bin/env bash
mkdir -p StudentSphere/src/main/java/com/studentsphere/{dao,model,servlet,util}
mkdir -p StudentSphere/src/main/webapp/{WEB-INF,assets/css,assets/js}
mkdir -p StudentSphere/database
touch StudentSphere/pom.xml StudentSphere/database/schema.sql
touch StudentSphere/src/main/webapp/{index.jsp,resources.jsp,hostels.jsp}
echo "StudentSphere folder structure created!"
