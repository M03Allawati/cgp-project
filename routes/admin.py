from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps
from models import db, User, Goal, Career, Mentor

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('dashboard.index'))
        return f(*args, **kwargs)
    return decorated


# ── Dashboard ────────────────────────────────────────────────────────────────
@admin_bp.route('/')
@login_required
@admin_required
def index():
    total_users   = User.query.count()
    total_goals   = Goal.query.count()
    total_mentors = Mentor.query.count()
    total_careers = Career.query.count()
    users         = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin/index.html',
                           total_users=total_users,
                           total_goals=total_goals,
                           total_mentors=total_mentors,
                           total_careers=total_careers,
                           users=users)


# ── Users ─────────────────────────────────────────────────────────────────────
@admin_bp.route('/users/<int:user_id>/toggle', methods=['POST'])
@login_required
@admin_required
def toggle_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == 'admin':
        flash('Cannot deactivate admin account.', 'warning')
        return redirect(url_for('admin.index'))
    user.is_active = not user.is_active
    db.session.commit()
    status = 'activated' if user.is_active else 'deactivated'
    flash(f'User "{user.name}" has been {status}.', 'success')
    return redirect(url_for('admin.index'))


@admin_bp.route('/users/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == 'admin':
        flash('Cannot delete admin account.', 'warning')
        return redirect(url_for('admin.index'))
    db.session.delete(user)
    db.session.commit()
    flash(f'User "{user.name}" has been deleted.', 'success')
    return redirect(url_for('admin.index'))


@admin_bp.route('/users/<int:user_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    if request.method == 'POST':
        user.name  = request.form.get('name', user.name).strip()
        user.email = request.form.get('email', user.email).strip().lower()
        new_role   = request.form.get('role', user.role)
        if new_role in ('user', 'mentor', 'admin'):
            user.role = new_role
        new_pw = request.form.get('password', '').strip()
        if new_pw:
            if len(new_pw) < 6:
                flash('Password must be at least 6 characters.', 'danger')
                return render_template('admin/edit_user.html', user=user)
            user.set_password(new_pw)
        db.session.commit()
        flash(f'User "{user.name}" updated.', 'success')
        return redirect(url_for('admin.index'))
    return render_template('admin/edit_user.html', user=user)


# ── Careers ───────────────────────────────────────────────────────────────────
@admin_bp.route('/careers')
@login_required
@admin_required
def careers():
    all_careers = Career.query.all()
    return render_template('admin/careers.html', careers=all_careers)


@admin_bp.route('/careers/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_career():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        if not name:
            flash('Career name is required.', 'danger')
            return render_template('admin/career_form.html', career=None)
        career = Career(
            name        = name,
            description = request.form.get('description', '').strip(),
            skills      = request.form.get('skills', '').strip(),
            salary      = request.form.get('salary', '').strip()
        )
        db.session.add(career)
        db.session.commit()
        flash(f'Career "{career.name}" added!', 'success')
        return redirect(url_for('admin.careers'))
    return render_template('admin/career_form.html', career=None)


@admin_bp.route('/careers/<int:career_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_career(career_id):
    career = Career.query.get_or_404(career_id)
    if request.method == 'POST':
        career.name        = request.form.get('name', career.name).strip()
        career.description = request.form.get('description', career.description).strip()
        career.skills      = request.form.get('skills', career.skills).strip()
        career.salary      = request.form.get('salary', career.salary).strip()
        if not career.name:
            flash('Career name is required.', 'danger')
            return render_template('admin/career_form.html', career=career)
        db.session.commit()
        flash(f'Career "{career.name}" updated!', 'success')
        return redirect(url_for('admin.careers'))
    return render_template('admin/career_form.html', career=career)


@admin_bp.route('/careers/<int:career_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_career(career_id):
    career = Career.query.get_or_404(career_id)
    name = career.name
    db.session.delete(career)
    db.session.commit()
    flash(f'Career "{name}" deleted.', 'info')
    return redirect(url_for('admin.careers'))


# ── Mentors ───────────────────────────────────────────────────────────────────
@admin_bp.route('/mentors')
@login_required
@admin_required
def mentors():
    all_mentors = Mentor.query.join(User).all()
    return render_template('admin/mentors.html', mentors=all_mentors)


@admin_bp.route('/mentors/<int:mentor_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_mentor(mentor_id):
    mentor = Mentor.query.get_or_404(mentor_id)
    if request.method == 'POST':
        mentor.expertise      = request.form.get('expertise', mentor.expertise).strip()
        mentor.bio            = request.form.get('bio', mentor.bio).strip()
        mentor.user.name      = request.form.get('name', mentor.user.name).strip()
        mentor.user.is_active = request.form.get('is_active') == 'on'
        db.session.commit()
        flash(f'Mentor "{mentor.user.name}" updated!', 'success')
        return redirect(url_for('admin.mentors'))
    return render_template('admin/edit_mentor.html', mentor=mentor)


@admin_bp.route('/mentors/<int:mentor_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_mentor(mentor_id):
    mentor = Mentor.query.get_or_404(mentor_id)
    name = mentor.user.name
    db.session.delete(mentor)
    db.session.commit()
    flash(f'Mentor "{name}" deleted.', 'info')
    return redirect(url_for('admin.mentors'))
