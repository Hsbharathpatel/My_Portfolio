from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from database import db, Project, Skill, ContactMessage, Experience
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portfolio.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here'

db.init_app(app)
CORS(app)

# Create tables
with app.app_context():
    db.create_all()
    
    # Add sample data if database is empty
    if not Skill.query.first():
        # Add sample skills
        skills = [
            Skill(name='Python', percentage=90, category='Backend'),
            Skill(name='JavaScript', percentage=85, category='Frontend'),
            Skill(name='React', percentage=80, category='Frontend'),
            Skill(name='Flask', percentage=85, category='Backend'),
            Skill(name='SQL', percentage=80, category='Database'),
            Skill(name='HTML/CSS', percentage=90, category='Frontend'),
        ]
        
        # Add sample projects
        projects = [
            Project(
                title='E-Commerce Platform',
                description='Full-stack e-commerce solution with payment integration',
                technologies='React, Node.js, MongoDB, Stripe',
                github_link='https://github.com/yourusername/project1',
                live_link='https://project1.com'
            ),
            Project(
                title='Task Management App',
                description='Collaborative task management system with real-time updates',
                technologies='Python, Flask, PostgreSQL, Socket.io',
                github_link='https://github.com/yourusername/project2',
                live_link='https://project2.com'
            ),
            Project(
                title='AI Chat Bot',
                description='Intelligent chatbot using NLP and machine learning',
                technologies='Python, TensorFlow, NLP, REST API',
                github_link='https://github.com/yourusername/project3',
                live_link='https://project3.com'
            )
        ]
        
        # Add sample experience
        experiences = [
            Experience(
                company='Tech Corp',
                position='Full Stack Developer',
                duration='2022 - Present',
                description='Developing scalable web applications',
                order=1
            ),
            Experience(
                company='StartUp Inc',
                position='Junior Developer',
                duration='2020 - 2022',
                description='Frontend development and API integration',
                order=2
            )
        ]
        
        for skill in skills:
            db.session.add(skill)
        for project in projects:
            db.session.add(project)
        for exp in experiences:
            db.session.add(exp)
        
        db.session.commit()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/projects')
def get_projects():
    projects = Project.query.all()
    return jsonify([{
        'id': p.id,
        'title': p.title,
        'description': p.description,
        'technologies': p.technologies,
        'github_link': p.github_link,
        'live_link': p.live_link
    } for p in projects])

@app.route('/api/skills')
def get_skills():
    skills = Skill.query.all()
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'percentage': s.percentage,
        'category': s.category
    } for s in skills])

@app.route('/api/experience')
def get_experience():
    experiences = Experience.query.order_by(Experience.order).all()
    return jsonify([{
        'id': e.id,
        'company': e.company,
        'position': e.position,
        'duration': e.duration,
        'description': e.description
    } for e in experiences])

@app.route('/api/contact', methods=['POST'])
def submit_contact():
    data = request.json
    message = ContactMessage(
        name=data['name'],
        email=data['email'],
        subject=data.get('subject', ''),
        message=data['message']
    )
    db.session.add(message)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Message sent successfully!'})

if __name__ == '__main__':
    app.run(debug=True)
