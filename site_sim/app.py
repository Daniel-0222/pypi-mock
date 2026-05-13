import os
import json
import hashlib
import re
from datetime import datetime
from flask import (Flask, render_template, request, redirect, url_for,
                   session, jsonify, flash, abort)
from models import db, Package, Release, ReleaseFile, User, Maintainer, Classifier
from seed_data import seed_database

app = Flask(__name__)
app.config['SECRET_KEY'] = 'pypi-mock-secret-key-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pypi_mock.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

CLASSIFIER_CATEGORIES = [
    'Framework', 'Topic', 'Development Status', 'License',
    'Programming Language', 'Operating System', 'Environment',
    'Intended Audience', 'Natural Language', 'Typing'
]


def init_db():
    db_path = os.path.join(os.path.dirname(__file__), 'instance', 'pypi_mock.db')
    if not os.path.exists(db_path):
        with app.app_context():
            db.create_all()
            seed_database(db)


@app.context_processor
def inject_globals():
    user = None
    if 'user_id' in session:
        user = db.session.get(User, session['user_id'])
    pkg_count = Package.query.count()
    return dict(current_user=user, total_packages=pkg_count)


# ─── Homepage ──────────────────────────────────────────────
@app.route('/')
def index():
    stats = {
        'projects': Package.query.count(),
        'releases': Release.query.count(),
        'files': ReleaseFile.query.count(),
        'users': User.query.count(),
    }
    return render_template('index.html', stats=stats)


# ─── Search ────────────────────────────────────────────────
@app.route('/search/')
def search():
    q = request.args.get('q', '').strip()
    classifier_filter = request.args.get('c', '').strip()
    page = request.args.get('page', 1, type=int)
    per_page = 20

    query = Package.query

    if q:
        like = f'%{q}%'
        query = query.filter(
            db.or_(
                Package.name.ilike(like),
                Package.summary.ilike(like),
                Package.description.ilike(like),
                Package.keywords.ilike(like),
            )
        )

    if classifier_filter:
        query = query.filter(Package.classifiers_json.contains(classifier_filter))

    total = query.count()
    packages = query.order_by(Package.downloads_count.desc()).offset((page - 1) * per_page).limit(per_page).all()
    total_pages = (total + per_page - 1) // per_page

    # Get classifier categories for sidebar
    all_classifiers = Classifier.query.order_by(Classifier.classifier).all()
    categories = {}
    for cl in all_classifiers:
        parts = cl.classifier.split(' :: ')
        cat = parts[0]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(cl.classifier)

    return render_template('search.html',
                           q=q, c=classifier_filter,
                           packages=packages,
                           page=page, total_pages=total_pages, total=total,
                           categories=categories,
                           category_order=CLASSIFIER_CATEGORIES)


# ─── Package Detail ────────────────────────────────────────
@app.route('/project/<name>/')
def package_detail(name):
    normalized = re.sub(r'[-_.]+', '-', name).lower()
    pkg = Package.query.filter(
        db.or_(
            Package.name == name,
            Package.normalized_name == normalized,
            db.func.lower(Package.name) == name.lower()
        )
    ).first()
    if not pkg:
        abort(404)

    releases = Release.query.filter_by(package_id=pkg.id).order_by(Release.upload_time.desc()).all()
    latest_release = releases[0] if releases else None
    files = []
    if latest_release:
        files = ReleaseFile.query.filter_by(release_id=latest_release.id).all()

    maintainer_list = Maintainer.query.filter_by(package_id=pkg.id).all()
    owners = []
    for m in maintainer_list:
        u = db.session.get(User, m.user_id)
        if u:
            owners.append(u)

    # Group classifiers
    classifier_groups = {}
    for cl in pkg.classifiers:
        parts = cl.split(' :: ', 1)
        cat = parts[0]
        val = parts[1] if len(parts) > 1 else cl
        if cat not in classifier_groups:
            classifier_groups[cat] = []
        classifier_groups[cat].append({'full': cl, 'value': val})

    return render_template('package_detail.html',
                           pkg=pkg, releases=releases,
                           latest_release=latest_release,
                           files=files, owners=owners,
                           classifier_groups=classifier_groups)


@app.route('/project/<name>/<version>/')
def package_version(name, version):
    return redirect(url_for('package_detail', name=name))


# ─── User Profile ──────────────────────────────────────────
@app.route('/user/<username>/')
def user_profile(username):
    user = User.query.filter_by(username=username).first_or_404()
    maintained = Maintainer.query.filter_by(user_id=user.id).all()
    packages = [db.session.get(Package, m.package_id) for m in maintained]
    packages = [p for p in packages if p]
    return render_template('user_profile.html', profile_user=user, packages=packages)


@app.route('/org/<name>/')
def org_profile(name):
    return redirect(url_for('user_profile', username=name))


# ─── Auth ──────────────────────────────────────────────────
@app.route('/account/login/', methods=['GET', 'POST'])
def login():
    next_url = request.args.get('next', '/')
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        user = User.query.filter_by(username=username).first()
        if user and user.password_hash == hashlib.sha256(password.encode()).hexdigest():
            session['user_id'] = user.id
            flash('Logged in successfully.', 'success')
            return redirect(next_url)
        flash('Invalid username or password.', 'error')
    return render_template('login.html', next_url=next_url)


@app.route('/account/logout/')
def logout():
    session.pop('user_id', None)
    flash('You have been logged out.', 'success')
    return redirect('/')


@app.route('/account/register/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '')
        email = request.form.get('email', '')
        username = request.form.get('username', '')
        password = request.form.get('password', '')

        if User.query.filter_by(username=username).first():
            flash('Username already exists.', 'error')
            return render_template('register.html')
        if User.query.filter_by(email=email).first():
            flash('Email already registered.', 'error')
            return render_template('register.html')

        user = User(
            name=name, email=email, username=username,
            password_hash=hashlib.sha256(password.encode()).hexdigest()
        )
        db.session.add(user)
        db.session.commit()
        session['user_id'] = user.id
        flash('Account created successfully!', 'success')
        return redirect('/')
    return render_template('register.html')


# ─── Static Pages ──────────────────────────────────────────
@app.route('/help/')
def help_page():
    return render_template('help.html')


@app.route('/classifiers/')
def classifiers_page():
    all_classifiers = Classifier.query.order_by(Classifier.classifier).all()
    return render_template('classifiers.html', classifiers=all_classifiers)


@app.route('/sponsors/')
def sponsors():
    return render_template('sponsors.html')


@app.route('/stats/')
def stats():
    data = {
        'total_packages': Package.query.count(),
        'total_releases': Release.query.count(),
        'total_files': ReleaseFile.query.count(),
        'total_users': User.query.count(),
    }
    return render_template('stats.html', data=data)


# ─── Your Projects (authenticated) ────────────────────────
@app.route('/manage/projects/')
def manage_projects():
    if 'user_id' not in session:
        return redirect(url_for('login', next=request.url))
    user = db.session.get(User, session['user_id'])
    maintained = Maintainer.query.filter_by(user_id=user.id).all()
    packages = [db.session.get(Package, m.package_id) for m in maintained]
    packages = [p for p in packages if p]
    return render_template('manage_projects.html', packages=packages)


# ─── Env Support Routes ───────────────────────────────────
@app.route('/env/reset', methods=['POST'])
def env_reset():
    db.drop_all()
    db.create_all()
    seed_database(db)
    return jsonify({'status': 'ok', 'message': 'Database reset successfully'})


@app.route('/env/state', methods=['GET'])
def env_state():
    packages = Package.query.all()
    users = User.query.all()
    return jsonify({
        'packages': [{'id': p.id, 'name': p.name, 'version': p.version} for p in packages],
        'users': [{'id': u.id, 'username': u.username, 'email': u.email} for u in users],
        'total_packages': len(packages),
        'total_users': len(users),
        'total_releases': Release.query.count(),
    })


@app.route('/env/login', methods=['POST'])
def env_login():
    data = request.get_json() or {}
    username = data.get('username', 'testuser')
    user = User.query.filter_by(username=username).first()
    if user:
        session['user_id'] = user.id
        return jsonify({'status': 'ok', 'user': user.username})
    return jsonify({'status': 'error', 'message': 'User not found'}), 404


# ─── Error Handlers ───────────────────────────────────────
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(e):
    return render_template('500.html'), 500


if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
