from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def welcome():
    return render_template('index.html')

@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/generate', methods=['POST'])
def generate():
    # Collecting form data
    name = request.form.get('name')
    education = request.form.get('education')
    skills = request.form.get('skills')
    projects = request.form.getlist('project[]')
    descriptions = request.form.getlist('description[]')
    email = request.form.get('email')
    linkedin = request.form.get('linkedin')
    github = request.form.get('github')
    contact = request.form.get('contact')
    about = request.form.get('about')

    # Handling file uploads
    photo = request.files.get('photo')
    resume = request.files.get('resume')

    if photo:
        photo_filename = secure_filename(photo.filename)
        photo_path = os.path.join(app.config['UPLOAD_FOLDER'], photo_filename)
        photo.save(photo_path)
        session['photo'] = photo_filename
    else:
        session['photo'] = None

    if resume:
        resume_filename = secure_filename(resume.filename)
        resume_path = os.path.join(app.config['UPLOAD_FOLDER'], resume_filename)
        resume.save(resume_path)
        session['resume'] = resume_filename
    else:
        session['resume'] = None

    # Storing other details in session
    session['name'] = name
    session['education'] = education
    session['skills'] = skills
    session['projects'] = projects
    session['descriptions'] = descriptions
    session['email'] = email
    session['linkedin'] = linkedin
    session['github'] = github
    session['contact'] = contact
    session['about'] = about

    return redirect(url_for('home'))

@app.route('/home')
def home():
    return render_template('home.html',
        name=session.get('name', ''),
        education=session.get('education', ''),
        skills=session.get('skills', ''),
        projects=zip(session.get('projects', []), session.get('descriptions', [])),
        email=session.get('email', ''),
        linkedin=session.get('linkedin', ''),
        github=session.get('github', ''),
        contact=session.get('contact', ''),
        about=session.get('about', ''),
        photo=session.get('photo'),
        resume=session.get('resume')
    )

@app.route('/about')
def about():
    return render_template('about.html',
        name=session.get('name', ''),
        education=session.get('education', ''),
        linkedin=session.get('linkedin', ''),
        github=session.get('github', ''),
        photo=session.get('photo', ''),
        resume=session.get('resume','')
    )

@app.route('/skills')
def skills():
    return render_template(
        'skills.html',
        name=session.get('name', ''),
        skills=session.get('skills', '')
    )

@app.route('/projects')
def projects():
    return render_template(
        'projects.html',
        projects=session.get('projects', []),
        descriptions=session.get('descriptions', [])
    )

@app.route('/contact')
def contact():
    return render_template('contact.html',
        name=session.get('name', ''),
        email=session.get('email', ''),
        contact=session.get('contact', ''),
    )

if __name__ == '__main__':
    app.run(debug=True)
