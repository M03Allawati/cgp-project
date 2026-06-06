from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id            = db.Column(db.Integer, primary_key=True)
    name          = db.Column(db.String(100), nullable=False)
    email         = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role          = db.Column(db.String(20), default='user')   # user / mentor / admin
    is_active     = db.Column(db.Boolean, default=True)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)

    goals            = db.relationship('Goal',    backref='owner',   lazy=True, cascade='all, delete-orphan')
    mentor_profile   = db.relationship('Mentor',  backref='user',    uselist=False, cascade='all, delete-orphan')
    sent_messages    = db.relationship('Message', foreign_keys='Message.sender_id',   backref='sender',   lazy=True)
    received_messages= db.relationship('Message', foreign_keys='Message.receiver_id', backref='receiver', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.email}>'


class Goal(db.Model):
    __tablename__ = 'goals'

    id          = db.Column(db.Integer, primary_key=True)
    user_id     = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title       = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    progress    = db.Column(db.Integer, default=0)   # 0–100
    career_id   = db.Column(db.Integer, db.ForeignKey('careers.id'), nullable=True)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    linked_career = db.relationship('Career', backref='goals')

    def __repr__(self):
        return f'<Goal {self.title}>'


class Career(db.Model):
    __tablename__ = 'careers'

    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    skills      = db.Column(db.Text)   # comma-separated
    salary      = db.Column(db.String(100))

    def __repr__(self):
        return f'<Career {self.name}>'


class Mentor(db.Model):
    __tablename__ = 'mentors'

    id        = db.Column(db.Integer, primary_key=True)
    user_id   = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    expertise = db.Column(db.String(200))
    bio       = db.Column(db.Text)

    sessions  = db.relationship('Session', backref='mentor', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Mentor {self.user_id}>'


class Session(db.Model):
    __tablename__ = 'sessions'

    id         = db.Column(db.Integer, primary_key=True)
    mentor_id  = db.Column(db.Integer, db.ForeignKey('mentors.id'), nullable=False)
    user_id    = db.Column(db.Integer, db.ForeignKey('users.id'),   nullable=False)
    status     = db.Column(db.String(30), default='pending')  # pending/confirmed/cancelled
    note       = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    requester  = db.relationship('User', backref='session_requests')

    def __repr__(self):
        return f'<Session mentor={self.mentor_id} user={self.user_id}>'


class Message(db.Model):
    __tablename__ = 'messages'

    id          = db.Column(db.Integer, primary_key=True)
    sender_id   = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content     = db.Column(db.Text, nullable=False)
    timestamp   = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Message from={self.sender_id} to={self.receiver_id}>'
