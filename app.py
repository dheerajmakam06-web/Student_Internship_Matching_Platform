from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from flask import Flask, render_template, request, redirect, session
import sqlite3
import os
app = Flask(__name__)
app.secret_key = "student_internship_platform_2026"
UPLOAD_FOLDER = "upload"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

DATABASE = "database/student_internship.db"


# ---------------- HOME PAGE ----------------
@app.route('/')
def home():
    return render_template("index.html")


# ---------------- STUDENT REGISTER ----------------
@app.route('/student_register')
def student_register():
    return render_template("register_student.html")


@app.route('/register_student', methods=['POST'])
def register_student():

    fullname = request.form['fullname']
    email = request.form['email']
    password = request.form['password']
    college = request.form['college']
    branch = request.form['branch']
    cgpa = request.form['cgpa']
    skills = request.form['skills']

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students(fullname,email,password,college,branch,cgpa,skills)
        VALUES(?,?,?,?,?,?,?)
    """, (fullname, email, password, college, branch, cgpa, skills))

    conn.commit()
    conn.close()

    return """
    <h2>Registration Successful!</h2>
    <a href="/student_login">Click Here to Login</a>
    """


# ---------------- STUDENT LOGIN ----------------
@app.route('/student_login', methods=['GET'])
def student_login():
    return render_template("login.html")
@app.route('/login', methods=['POST'])
def login():

    email = request.form['email']
    password = request.form['password']

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE email=? AND password=?",
        (email, password)
    )

    student = cursor.fetchone()

    conn.close()

    if student:
        session["student_id"] = student[0]
        session["student_name"] = student[1]
        session["student_email"] = student[2]

        return redirect("/dashboard")

    else:
        return "<h2>Invalid Email or Password!</h2>"

# ---------------- COMPANY REGISTER ----------------
@app.route('/company_register')
def company_register():
    return render_template("register_company.html")


@app.route('/register_company', methods=['POST'])
def register_company():

    company_name = request.form['company_name']
    hr_name = request.form['hr_name']
    email = request.form['email']
    password = request.form['password']
    location = request.form['location']

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO companies(company_name,hr_name,email,password,location)
        VALUES(?,?,?,?,?)
    """, (company_name, hr_name, email, password, location))

    conn.commit()
    conn.close()

    return """
    <h2>Company Registered Successfully!</h2>
    <a href="/company_login">Click Here to Login</a>
    """


# ---------------- COMPANY LOGIN ----------------
@app.route('/company_login')
def company_login():
    return render_template("company_login.html")


@app.route('/company_login', methods=['POST'])
def company_login_post():

    email = request.form['email']
    password = request.form['password']

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM companies WHERE email=? AND password=?",
        (email, password)
    )

    company = cursor.fetchone()

    conn.close()

    if company:
        return render_template("company_dashboard.html", company=company)
    else:
        return "<h2>Invalid Company Login!</h2>"


# ---------------- POST INTERNSHIP ----------------
@app.route('/post_internship')
def post_page():
    return render_template("post_internship.html")


@app.route('/post_internship', methods=['POST'])
def post_internship():

    title = request.form['title']
    company = request.form['company']
    location = request.form['location']
    duration = request.form['duration']
    stipend = request.form['stipend']
    skills = request.form['skills']

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO internships(title,company,location,duration,stipend,skills)
        VALUES(?,?,?,?,?,?)
    """, (title, company, location, duration, stipend, skills))

    conn.commit()
    conn.close()

    return """
    <h2>Internship Posted Successfully!</h2>
    <a href="/internships">View Internships</a>
    """


# ---------------- VIEW INTERNSHIPS ----------------
@app.route('/internships')
def internships():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM internships")

    internships = cursor.fetchall()

    conn.close()

    return render_template(
        "internships.html",
        internships=internships
    )


# ---------------- RUN APP ----------------
@app.route('/apply/<int:id>')
def apply(id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM internships WHERE id=?", (id,))
    internship = cursor.fetchone()

    if internship:

        cursor.execute("""
        INSERT INTO applications
        (student_name, student_email, internship_title, company_name)
        VALUES (?,?,?,?)
        """, (
            "Demo Student",
            "student@gmail.com",
            internship[1],
            internship[2]
        ))

        conn.commit()

    conn.close()

    return "<h2>Application Submitted Successfully!</h2>"
@app.route('/my_applications')
def my_applications():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM applications")

    applications = cursor.fetchall()

    conn.close()

    return render_template(
        "my_applications.html",
        applications=applications
    )
# ---------------- VIEW APPLICANTS ----------------

@app.route('/view_applicants')
def view_applicants():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM applications
    """)

    applicants = cursor.fetchall()

    conn.close()

    return render_template(
        "view_applicants.html",
        applicants=applicants
    )
# ---------------- ACCEPT APPLICATION ----------------

@app.route('/accept/<int:id>')
def accept_application(id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE applications
        SET status='Accepted'
        WHERE id=?
    """,(id,))

    conn.commit()
    conn.close()

    return redirect('/view_applicants')


# ---------------- REJECT APPLICATION ----------------

@app.route('/reject/<int:id>')
def reject_application(id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE applications
        SET status='Rejected'
        WHERE id=?
    """,(id,))

    conn.commit()
    conn.close()

    return redirect('/view_applicants')
# ---------------- UPLOAD RESUME ----------------

@app.route('/upload_resume')
def upload_resume_page():
    return render_template("upload_resume.html")


@app.route('/upload_resume', methods=['POST'])
def upload_resume():

    resume = request.files['resume']

    if resume.filename != "":

        filepath = os.path.join(
            app.config['UPLOAD_FOLDER'],
            resume.filename
        )

        resume.save(filepath)

        return "<h2>Resume Uploaded Successfully!</h2>"

    return "<h2>No File Selected!</h2>"
# ---------------- AI RECOMMENDATIONS ----------------

@app.route('/recommendations')
def recommendations():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Demo student skills
    student_skills = "Python SQL Flask"

    cursor.execute("SELECT * FROM internships")
    rows = cursor.fetchall()

    internships = []

    for row in rows:

        internship_skills = row[6]

        vectorizer = CountVectorizer().fit_transform(
            [student_skills, internship_skills]
        )

        similarity = cosine_similarity(vectorizer)

        score = round(similarity[0][1] * 100)

        internships.append({
            "title": row[1],
            "company": row[2],
            "skills": internship_skills,
            "score": score
        })

    conn.close()

    internships.sort(key=lambda x: x["score"], reverse=True)

    return render_template(
        "recommendations.html",
        internships=internships
    )
# ---------------- STUDENT DASHBOARD ----------------

@app.route('/dashboard')
def dashboard():

    # Check whether the student is logged in
    if "student_id" not in session:
        return redirect("/student_login")

    student = (
        session["student_id"],
        session["student_name"],
        session["student_email"]
    )

    return render_template("dashboard.html", student=student)
# ---------------- LOGOUT ----------------

@app.route('/logout')
def logout():

    session.clear()

    return redirect("/")
if __name__ == '__main__':
  
 app.run(debug=True)