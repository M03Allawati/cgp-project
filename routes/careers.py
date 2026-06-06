from flask import Blueprint, render_template, request
from flask_login import login_required
from models import Career

careers_bp = Blueprint('careers', __name__)


@careers_bp.route('/careers')
@login_required
def index():
    query  = request.args.get('q', '').strip()
    skill  = request.args.get('skill', '').strip()

    careers = Career.query

    if query:
        careers = careers.filter(Career.name.ilike(f'%{query}%'))
    if skill:
        careers = careers.filter(Career.skills.ilike(f'%{skill}%'))

    careers = careers.all()
    return render_template('careers/index.html', careers=careers, query=query, skill=skill)
