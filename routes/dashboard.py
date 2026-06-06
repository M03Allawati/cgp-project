from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import Goal, Message, Session

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/dashboard')
@login_required
def index():
    goals        = Goal.query.filter_by(user_id=current_user.id).all()
    avg_progress = (sum(g.progress for g in goals) // len(goals)) if goals else 0

    unread_msgs  = Message.query.filter_by(receiver_id=current_user.id).count()
    sessions     = Session.query.filter_by(user_id=current_user.id).order_by(Session.created_at.desc()).limit(5).all()

    return render_template('dashboard/index.html',
                           goals=goals,
                           avg_progress=avg_progress,
                           unread_msgs=unread_msgs,
                           sessions=sessions)
