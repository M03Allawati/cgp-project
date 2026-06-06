from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db, Mentor, Session, User

mentors_bp = Blueprint('mentors', __name__)


@mentors_bp.route('/mentors')
@login_required
def index():
    mentors = Mentor.query.join(User).filter(User.is_active == True).all()
    return render_template('mentors/index.html', mentors=mentors)


@mentors_bp.route('/mentors/<int:mentor_id>')
@login_required
def profile(mentor_id):
    mentor = Mentor.query.get_or_404(mentor_id)
    return render_template('mentors/profile.html', mentor=mentor)


@mentors_bp.route('/mentors/<int:mentor_id>/book', methods=['POST'])
@login_required
def book(mentor_id):
    mentor = Mentor.query.get_or_404(mentor_id)
    note   = request.form.get('note', '').strip()

    # prevent duplicate pending request
    existing = Session.query.filter_by(
        mentor_id=mentor_id,
        user_id=current_user.id,
        status='pending'
    ).first()

    if existing:
        flash('You already have a pending session with this mentor.', 'warning')
        return redirect(url_for('mentors.profile', mentor_id=mentor_id))

    session = Session(mentor_id=mentor_id, user_id=current_user.id, note=note)
    db.session.add(session)
    db.session.commit()
    flash('Session request sent!', 'success')
    return redirect(url_for('mentors.profile', mentor_id=mentor_id))
