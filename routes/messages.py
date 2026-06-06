from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db, Message, User
from sqlalchemy import or_

messages_bp = Blueprint('messages', __name__)


@messages_bp.route('/messages')
@login_required
def index():
    # get list of unique conversation partners
    sent     = db.session.query(Message.receiver_id).filter_by(sender_id=current_user.id)
    received = db.session.query(Message.sender_id).filter_by(receiver_id=current_user.id)
    partner_ids = {r[0] for r in sent.all()} | {r[0] for r in received.all()}
    partners = User.query.filter(User.id.in_(partner_ids)).all()
    return render_template('messages/index.html', partners=partners)


@messages_bp.route('/messages/<int:user_id>', methods=['GET', 'POST'])
@login_required
def conversation(user_id):
    other = User.query.get_or_404(user_id)

    if request.method == 'POST':
        content = request.form.get('content', '').strip()
        if not content:
            flash('Message cannot be empty.', 'danger')
            return redirect(url_for('messages.conversation', user_id=user_id))

        msg = Message(sender_id=current_user.id, receiver_id=user_id, content=content)
        db.session.add(msg)
        db.session.commit()
        return redirect(url_for('messages.conversation', user_id=user_id))

    msgs = Message.query.filter(
        or_(
            (Message.sender_id == current_user.id)   & (Message.receiver_id == user_id),
            (Message.sender_id == user_id)            & (Message.receiver_id == current_user.id)
        )
    ).order_by(Message.timestamp.asc()).all()

    return render_template('messages/conversation.html', other=other, msgs=msgs)
