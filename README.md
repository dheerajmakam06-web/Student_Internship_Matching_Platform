# 🎓 Student Internship Matching Platform

## 📌 Overview

The **Student Internship Matching Platform** is an AI-powered platform designed to help students find suitable internship opportunities based on their education, skills, interests, and career goals.

The system analyzes student profiles and internship requirements to recommend the most relevant internships, reducing the gap between students and companies.

---

## 🚀 Features

### 👨‍🎓 Student Profile Management
- Students can create and manage their profiles.
- Add educational details, skills, projects, and interests.
- Maintain a personalized career profile.

### 🎯 AI-Based Internship Recommendation
- Matches students with suitable internships.
- Uses student skills and internship requirements for recommendations.
- Provides relevant opportunities based on profile similarity.

### 🏢 Internship Management
- Stores internship details.
- Helps companies reach suitable candidates.
- Filters internships according to student preferences.

### 📊 Smart Matching System
- Analyzes:
  - Education background
  - Technical skills
  - Domain interests
  - Project experience

---

## 🛠️ Technologies Used

### Backend
- Python
- Flask

### AI & Machine Learning
- Scikit-learn
- Pandas
- NumPy

### Frontend
- HTML
- CSS
- JavaScript

### Database
- SQLite / MySQL

### Development Tools
- VS Code
- Git & GitHub

---

## 📂 Project Structure
Student_Internship_Matching_Platform/
│
├── app.py                    # Main Flask application
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── database.db               # SQLite database
├── README.md                 # Project documentation
│
├── models/
│   ├── __init__.py
│   ├── student.py            # Student model
│   ├── company.py            # Company model
│   ├── internship.py         # Internship model
│   └── application.py        # Internship application model
│
├── routes/
│   ├── __init__.py
│   ├── auth.py               # Login & registration routes
│   ├── student.py            # Student dashboard routes
│   ├── company.py            # Company dashboard routes
│   ├── internship.py         # Internship CRUD routes
│   └── admin.py              # Admin routes (optional)
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register_student.html
│   ├── register_company.html
│   │
│   ├── student/
│   │   ├── dashboard.html
│   │   ├── profile.html
│   │   ├── internships.html
│   │   ├── applications.html
│   │   └── recommendations.html
│   │
│   ├── company/
│   │   ├── dashboard.html
│   │   ├── post_internship.html
│   │   ├── manage_internships.html
│   │   ├── applicants.html
│   │   └── profile.html
│   │
│   └── admin/
│       ├── dashboard.html
│       ├── students.html
│       ├── companies.html
│       └── internships.html
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── dashboard.css
│   │   └── login.css
│   │
│   ├── js/
│   │   ├── script.js
│   │   ├── validation.js
│   │   └── search.js
│   │
│   ├── images/
│   │   ├── logo.png
│   │   ├── banner.jpg
│   │   └── icons/
│   │
│   └── uploads/
│       └── resumes/
│
├── database/
│   ├── create_db.py          
│   ├── seed_data.py          
│   └── schema.sql           
│
├── utils/
│   ├── auth.py              
│   ├── matching.py           
│   ├── validators.py        
│   └── file_upload.py        
│
├── tests/
│   ├── test_auth.py
│   ├── test_student.py
│   ├── test_company.py
│   └── test_matching.py
│
└── docs/
    ├── ER_Diagram.png
    ├── Flowchart.png
    └── Project_Report.pdf

** Author **
Dheeraj nadh makam 
lahari konduru
lahari gandla



    
