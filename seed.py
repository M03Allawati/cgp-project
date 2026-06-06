"""
Run once to populate the database with sample data.
Usage: python seed.py
"""
from app import create_app
from models import db, User, Career, Mentor, Goal

app = create_app()

with app.app_context():
    db.create_all()

    # ── Admin ──────────────────────────────────────────────────────────────
    if not User.query.filter_by(email='admin@cgp.com').first():
        admin = User(name='Admin', email='admin@cgp.com', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)

    # ── Mentors ────────────────────────────────────────────────────────────
    mentor_data = [
        dict(name='Sara Ahmed',   email='sara@cgp.com',   expertise='Data Science & ML',
             bio='10 years in AI/ML at top tech companies.'),
        dict(name='Khalid Omar',  email='khalid@cgp.com', expertise='Web Development',
             bio='Full-stack engineer, loves React and Python.'),
        dict(name='Layla Hassan', email='layla@cgp.com',  expertise='Product Management',
             bio='PM at a SaaS startup, passionate about user research.'),
    ]
    for m in mentor_data:
        if not User.query.filter_by(email=m['email']).first():
            u = User(name=m['name'], email=m['email'], role='mentor')
            u.set_password('mentor123')
            db.session.add(u)
            db.session.flush()
            mentor = Mentor(user_id=u.id, expertise=m['expertise'], bio=m['bio'])
            db.session.add(mentor)

    # ── Regular user ───────────────────────────────────────────────────────
    if not User.query.filter_by(email='user@cgp.com').first():
        user = User(name='Ali Hassan', email='user@cgp.com', role='user')
        user.set_password('user123')
        db.session.add(user)
        db.session.flush()
        db.session.add(Goal(user_id=user.id, title='Learn Python',
                            description='Master Python for data science', progress=60))
        db.session.add(Goal(user_id=user.id, title='Build Portfolio',
                            description='Create 3 projects on GitHub', progress=30))

    # ── Careers ────────────────────────────────────────────────────────────
    careers = [
        Career(name='Data Scientist',
               description='Analyse data and build machine learning models.',
               skills='Python, Statistics, Machine Learning, SQL, TensorFlow',
               salary='$95,000 – $140,000'),
        Career(name='Full-Stack Developer',
               description='Build web apps from database to UI.',
               skills='JavaScript, React, Node.js, Python, Flask, SQL',
               salary='$85,000 – $130,000'),
        Career(name='Product Manager',
               description='Define product vision and coordinate teams.',
               skills='Communication, Agile, Analytics, Roadmapping, UX',
               salary='$90,000 – $150,000'),
        Career(name='DevOps Engineer',
               description='Manage CI/CD pipelines and cloud infrastructure.',
               skills='Docker, Kubernetes, AWS, Linux, CI/CD',
               salary='$100,000 – $145,000'),
        Career(name='UX Designer',
               description='Design intuitive and beautiful user experiences.',
               skills='Figma, User Research, Prototyping, CSS, Usability Testing',
               salary='$75,000 – $120,000'),
        Career(name='Cybersecurity Analyst',
               description='Protect systems from threats and vulnerabilities.',
               skills='Networking, Linux, Python, Penetration Testing, SIEM',
               salary='$85,000 – $135,000'),
    ]
    for c in careers:
        if not Career.query.filter_by(name=c.name).first():
            db.session.add(c)

    db.session.commit()
    print("✅  Database seeded successfully!")
    print("──────────────────────────────────")
    print("  Admin  : admin@cgp.com  / admin123")
    print("  User   : user@cgp.com   / user123")
    print("  Mentor : sara@cgp.com   / mentor123")
