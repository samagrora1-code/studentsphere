import os

folders = [
    "StudentSphere/src/main/java/com/studentsphere/dao",
    "StudentSphere/src/main/java/com/studentsphere/model",
    "StudentSphere/src/main/java/com/studentsphere/servlet",
    "StudentSphere/src/main/java/com/studentsphere/util",
    "StudentSphere/src/main/webapp/WEB-INF",
    "StudentSphere/src/main/webapp/assets/css",
    "StudentSphere/src/main/webapp/assets/js",
    "StudentSphere/database",
]

empty_files = [
    "StudentSphere/pom.xml",
    "StudentSphere/database/schema.sql",
    "StudentSphere/src/main/java/com/studentsphere/util/DBConnection.java",
    "StudentSphere/src/main/java/com/studentsphere/util/DistanceCalculator.java",
    "StudentSphere/src/main/java/com/studentsphere/model/Item.java",
    "StudentSphere/src/main/java/com/studentsphere/model/Hostel.java",
    "StudentSphere/src/main/java/com/studentsphere/dao/ItemDAO.java",
    "StudentSphere/src/main/java/com/studentsphere/dao/HostelDAO.java",
    "StudentSphere/src/main/java/com/studentsphere/servlet/ResourceServlet.java",
    "StudentSphere/src/main/java/com/studentsphere/servlet/HostelServlet.java",
    "StudentSphere/src/main/webapp/WEB-INF/web.xml",
    "StudentSphere/src/main/webapp/index.jsp",
    "StudentSphere/src/main/webapp/resources.jsp",
    "StudentSphere/src/main/webapp/hostels.jsp",
    "StudentSphere/src/main/webapp/assets/css/style.css",
    "StudentSphere/src/main/webapp/assets/js/app.js",
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for filepath in empty_files:
    if not os.path.exists(filepath):
        with open(filepath, "w", encoding="utf-8") as f:
            pass

print("StudentSphere project folders and files created successfully!")
