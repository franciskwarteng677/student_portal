# Student Portal Management System

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> A professional Flask-based student records management system for registering students, storing application details, managing admission status, and reviewing student profiles.

## Project Overview

The **Student Portal Management System** is a web application built with Flask to simplify student registration and admission record management. It provides a clean interface for collecting student information, uploading profile images, storing records in a SQLite database, filtering student data, and updating admission decisions.

This project demonstrates practical backend development, form handling, template rendering, file uploads, database operations, and user-friendly web application design. It is suitable for academic assessment, beginner-to-intermediate Flask portfolio work, and demonstrating full-stack fundamentals to recruiters.

## Features

- Register students with personal, contact, guardian, and academic information
- Upload and store student profile images
- Validate required form fields and supported image types
- Store student records using SQLite
- View all registered students in a structured records page
- Filter students by name, gender, admission status, and minimum JAMB score
- View detailed student profiles
- Update admission status as undecided, admitted, or rejected
- Delete student records when needed
- Dynamically load local government options based on selected region
- Display user feedback through flash messages
- Use reusable HTML templates for consistent page layout

## Screenshots

Add screenshots to a `screenshots/` folder and update the image paths below when ready.

### Home Page

![Home Page Screenshot](screenshots/home-page.png)

### Registration Form

![Registration Form Screenshot](screenshots/registration-form.png)

### Students Records

![Students Records Screenshot](screenshots/students-records.png)

### Student Details

![Student Details Screenshot](screenshots/student-details.png)

## Technologies Used

- **Python** - Core programming language
- **Flask** - Web framework for routing, templates, requests, and responses
- **SQLite** - Lightweight relational database for student records
- **HTML5** - Page structure and templates
- **CSS3** - Styling and responsive interface design
- **JavaScript** - Dynamic frontend behavior
- **Werkzeug** - Secure filename handling and Flask utilities

## Project Structure

```text
student_portal/
├── app.py
├── requirements.txt
├── students.db
├── README.md
├── .gitignore
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── uploads/
└── templates/
    ├── base.html
    ├── detail.html
    ├── form.html
    ├── home.html
    └── students.html
```

## Installation

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/franciskwarteng677/student_portal.git
cd student_portal
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

On Windows:

```bash
venv\Scripts\activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

### 6. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## Usage

1. Open the application in your browser.
2. Use the navigation bar to go to the registration form.
3. Enter the student's required information.
4. Upload a valid student image file.
5. Submit the form to create a student record.
6. Visit the students page to review all saved records.
7. Use filters to search by name, gender, admission status, or JAMB score.
8. Open a student profile to view full details.
9. Update admission status when a decision is made.
10. Delete records that are no longer needed.

## Assignment Objectives Covered

- Build a Flask web application with multiple routes
- Render dynamic HTML templates using Jinja
- Handle form submission with server-side validation
- Upload and store image files securely
- Store and retrieve records using SQLite
- Implement CRUD operations for student data
- Use static CSS and JavaScript assets
- Create a reusable base layout
- Provide filtered student record searches
- Return JSON data for dynamic frontend behavior
- Organize a project using a clear folder structure
- Manage dependencies with `requirements.txt`

## Future Improvements

- Add user authentication for admin access
- Move configuration values into environment variables
- Add pagination for large student record lists
- Include export options such as CSV or PDF
- Add automated tests for routes and validation logic
- Improve accessibility and keyboard navigation
- Add dashboard analytics for admission statistics
- Deploy the application to a cloud hosting platform
- Add a dedicated screenshots folder with live project images
- Replace the development SQLite database with a production-ready database when scaling

## License

This project does not currently include a license file. If you choose to make it open source later, the repository can include an MIT License.

## Credits

Developed as a Flask student portal project to demonstrate web application development, database integration, form handling, and student record management.

## Contact

**Francis Kwarteng**

- GitHub: `https://github.com/franciskwarteng677`
- LinkedIn: `https://www.linkedin.com/in/francis-kwarteng-53065734b`
