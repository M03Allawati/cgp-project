from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from models import db, Goal, Career

goals_bp = Blueprint('goals', __name__)


@goals_bp.route('/goals')
@login_required
def index():
    goals   = Goal.query.filter_by(user_id=current_user.id).all()
    careers = Career.query.all()
    return render_template('dashboard/goals.html', goals=goals, careers=careers)


@goals_bp.route('/goals/create', methods=['POST'])
@login_required
def create():
    title       = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    career_id   = request.form.get('career_id') or None

    if not title:
        flash('Goal title is required.', 'danger')
        return redirect(url_for('goals.index'))

    goal = Goal(user_id=current_user.id,
                title=title,
                description=description,
                career_id=career_id,
                progress=0)
    db.session.add(goal)
    db.session.commit()
    flash('Goal created!', 'success')
    return redirect(url_for('goals.index'))


@goals_bp.route('/goals/<int:goal_id>/update', methods=['POST'])
@login_required
def update(goal_id):
    goal = Goal.query.get_or_404(goal_id)

    if goal.user_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('goals.index'))

    goal.title       = request.form.get('title', goal.title).strip()
    goal.description = request.form.get('description', goal.description).strip()
    progress         = request.form.get('progress', goal.progress)

    try:
        goal.progress = max(0, min(100, int(progress)))
    except ValueError:
        pass

    db.session.commit()
    flash('Goal updated!', 'success')
    return redirect(url_for('goals.index'))


@goals_bp.route('/goals/<int:goal_id>/delete', methods=['POST'])
@login_required
def delete(goal_id):
    goal = Goal.query.get_or_404(goal_id)

    if goal.user_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('goals.index'))

    db.session.delete(goal)
    db.session.commit()
    flash('Goal deleted.', 'info')
    return redirect(url_for('goals.index'))
