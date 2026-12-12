# **NEXORA – College Grievance Management System**

A centralized, college-centric grievance management and campus issue tracking platform designed to make complaint handling more transparent, structured, and accountable.

NEXORA provides a digital platform where students can raise campus-related grievances, track their progress, and support issues reported by other students. It provides dedicated interfaces for students, staff, and administrators to streamline grievance management.

## **Key Features**

### **1. Role-Based Access**
- Separate login experiences for Students, Staff, and Administrators.
- Role-specific dashboards and navigation.
- Dedicated access to grievance management functionalities.

### **2. Grievance Management**
- Submit complaints with titles, descriptions, categories, and locations.
- Classify grievances based on priority: Low, Medium, High, and Urgent.
- Choose between Public and Private complaint modes.
- Track complaints using unique grievance IDs.

### **3. Public Grievance Board**
- View publicly reported campus issues.
- Support existing grievances through an upvoting mechanism.
- Discover issues based on categories and priority.

### **4. Complaint Tracking and Resolution**
- Track grievance status through multiple stages:
  - Submitted
  - Seen
  - Assigned
  - In Progress
  - Resolved
  - Reopened
- Maintain a chronological timeline of updates and remarks.
- Allow students to provide feedback on resolved complaints.

### **5. Notifications and Analytics**
- In-app notifications for grievance updates.
- Dashboard statistics and grievance insights.
- Visual analytics and charts using Chart.js.
- Search, filtering, and sorting functionalities.

### **6. Responsive User Interface**
- Modern dashboard-based interface.
- Responsive layouts for desktop, tablet, and mobile devices.
- Dedicated profile and grievance management sections.

## **Technology Stack**

| Component | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| UI Library | React 18 |
| Transpilation | Babel |
| Charts | Chart.js |
| Backend | Python, Flask |
| Database | MySQL |
| Database Connector | mysql-connector-python |

## **Project Structure**

```text
NEXORA/
│
├── Nexoraweb.html
├── app.py
├── database.sql
│
├── img/
│   ├── cvr_logo.png
│   ├── campus_main.png
│   ├── campus_garden.png
│   └── it_infra.png
│
└── README.md
```

## **Getting Started**

### **Prerequisites**
- Python 3.x
- MySQL Server
- A modern web browser
- pip (Python package manager)

### **1. Clone the Repository**

```bash
git clone <https://github.com/AKE05K6/Nexora-Campus-Grievance-System.git>
cd Nexora-Campus-Grievance-System
```

### **2. Set Up the Database**

Open MySQL Workbench or MySQL Command Line Client and execute:

```sql
SOURCE database.sql;
```

This creates the `nexora_db` database along with the required tables.

### **3. Install Backend Dependencies**

```bash
pip install flask mysql-connector-python
```

### **4. Configure Database Credentials**

Update the database connection settings in `app.py` according to your local MySQL configuration.

### **5. Run the Flask Backend**

```bash
python app.py
```

The Flask development server will start at:

```text
http://127.0.0.1:5000/
```

### **6. Launch the Frontend**

Open `Nexoraweb.html` in your web browser to access the NEXORA interface.

**Note:** The current frontend uses browser local storage for its application data and demo authentication. The Flask API and MySQL database are provided as a separate backend component. Frontend-to-backend integration is not yet established.

## **Grievance Workflow**

1. **Submit:** Students raise a grievance with relevant details.
2. **Review:** Administrators review the submitted grievance.
3. **Assign:** The issue is directed to the relevant department.
4. **Resolve:** The responsible team works towards resolving the issue.
5. **Verify:** Students review the resolution and provide feedback.
6. **Close:** The grievance is marked resolved, with the option to reopen if the issue persists.

## **Future Enhancements**

- Complete integration between the React frontend, Flask backend, and MySQL database.
- Secure authentication using password hashing and session management.
- Automated grievance escalation for unresolved complaints.
- Email and push notifications.
- File and image upload support with persistent storage.
- Advanced analytics and department-level performance reporting.
- Deployment to a cloud hosting platform.

## **Project Objective**

NEXORA aims to replace fragmented, manual complaint-handling processes with a centralized digital grievance management system.

By introducing structured complaint tracking, role-based access, public issue visibility, and transparent resolution workflows, the platform aims to improve communication between students, staff, and college administration.

## **Contributors**

- E. Abhijith Kailash
- G. Rutheesh Reddy
- N. Srinith Reddy.

**Project:** NEXORA – College Grievance Management System

**Institution:** CVR College of Engineering

Built as a student project to improve campus communication, transparency, and accountability.
