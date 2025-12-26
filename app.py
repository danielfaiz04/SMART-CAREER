from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Job
from ai_engine import get_job_matches
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'smartcareer-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///smartcareer.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    if not query:
        return redirect(url_for('index'))
    
    all_jobs = Job.query.all()
    
    # Use our AI Engine to find matches
    matched_jobs = get_job_matches(query, all_jobs)
    
    return render_template('results.html', jobs=matched_jobs, query=query)

@app.route('/job/<int:job_id>')
def job_detail(job_id):
    job = Job.query.get_or_404(job_id)
    return render_template('job_detail.html', job=job)

@app.route('/employer', methods=['GET', 'POST'])
def employer():
    if request.method == 'POST':
        new_job = Job(
            title=request.form['title'],
            company=request.form['company'],
            location=request.form['location'],
            description=request.form['description'],
            skills=request.form['skills'],
            contact_email=request.form['contact_email'],
            contact_phone=request.form['contact_phone']
        )
        db.session.add(new_job)
        db.session.commit()
        flash('Job posted successfully!', 'success')
        return redirect(url_for('employer'))
        
    return render_template('employer.html')

def create_dummy_data():
    """Seed the database with some clear examples if empty."""
    if Job.query.count() == 0:
        jobs = [
            Job(
                title="Python Backend Developer",
                company="TechCorp Solutions",
                location="Jakarta/Remote",
                description="We are looking for an experienced Python developer to build scalable APIs using Flask and Django. Experience with AI/ML is a plus.",
                skills="Python, Flask, Django, SQL, REST API, Machine Learning",
                contact_email="careers@techcorp.com",
                contact_phone="+628123456789"
            ),
            Job(
                title="Frontend Engineer (React)",
                company="Creative Digital",
                location="Bandung",
                description="Join our creative team to build stunning web interfaces. You should have a strong eye for design and performance.",
                skills="JavaScript, React, CSS, HTML, Tailwind, UX/UI",
                contact_email="jobs@creativedigital.id",
                contact_phone="+628987654321"
            ),
            Job(
                title="Data Analyst",
                company="Insight Data",
                location="Surabaya",
                description="Analyze large datasets to help us make better business decisions. Proficiency in Python and visualization tools required.",
                skills="Python, Pandas, SQL, Tableau, Data Analysis, Statistics",
                contact_email="hr@insightdata.co.id",
                contact_phone="+62811223344"
            )
        ]
        db.session.add_all(jobs)
        db.session.commit()
        print("Dummy data created.")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        create_dummy_data()
    app.run(debug=True, port=5000)
