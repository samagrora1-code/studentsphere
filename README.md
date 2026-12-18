# StudentSphere — Starter Project & File Generator

This archive contains the complete folder structure and starter files for the **StudentSphere** Java/JSP/Servlet/MySQL project, plus a one-click script (`create_project.py` / `setup.bat` / `setup.sh`) if you want to recreate the directory skeleton anywhere on your computer.

## Folder Structure
- `pom.xml` — Maven configuration (Jakarta Servlet API, JSTL, MySQL Connector/J, Gson)
- `database/schema.sql` — MySQL database, tables (`items`, `hostels`), and sample data
- `src/main/java/com/studentsphere/util/DBConnection.java` — JDBC connection utility
- `src/main/java/com/studentsphere/util/DistanceCalculator.java` — Haversine distance calculator
- `src/main/java/com/studentsphere/model/` — `Item.java` and `Hostel.java` models
- `src/main/webapp/` — `index.jsp`, `resources.jsp`, `hostels.jsp`, CSS, and JS files
