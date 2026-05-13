from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()


class Package(db.Model):
    __tablename__ = 'packages'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, unique=True)
    normalized_name = db.Column(db.String(200), nullable=False, unique=True, index=True)
    version = db.Column(db.String(50), nullable=False)
    summary = db.Column(db.String(500))
    description = db.Column(db.Text)
    author = db.Column(db.String(200))
    author_email = db.Column(db.String(200))
    license = db.Column(db.String(200))
    requires_python = db.Column(db.String(100))
    homepage_url = db.Column(db.String(500))
    source_url = db.Column(db.String(500))
    documentation_url = db.Column(db.String(500))
    classifiers_json = db.Column(db.Text, default='[]')
    keywords = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    downloads_count = db.Column(db.Integer, default=0)
    stars = db.Column(db.Integer, default=0)
    forks = db.Column(db.Integer, default=0)
    open_issues = db.Column(db.Integer, default=0)
    open_prs = db.Column(db.Integer, default=0)
    provides_extra = db.Column(db.String(500))

    releases = db.relationship('Release', backref='package', lazy='dynamic', order_by='Release.upload_time.desc()')
    maintainers = db.relationship('Maintainer', backref='package', lazy='dynamic')

    @property
    def classifiers(self):
        try:
            return json.loads(self.classifiers_json) if self.classifiers_json else []
        except (json.JSONDecodeError, TypeError):
            return []

    @classifiers.setter
    def classifiers(self, value):
        self.classifiers_json = json.dumps(value) if value else '[]'

    def __repr__(self):
        return f'<Package {self.name}>'


class Release(db.Model):
    __tablename__ = 'releases'

    id = db.Column(db.Integer, primary_key=True)
    package_id = db.Column(db.Integer, db.ForeignKey('packages.id'), nullable=False)
    version = db.Column(db.String(50), nullable=False)
    upload_time = db.Column(db.DateTime, default=datetime.utcnow)
    is_prerelease = db.Column(db.Boolean, default=False)
    python_requires = db.Column(db.String(100))
    yanked = db.Column(db.Boolean, default=False)

    files = db.relationship('ReleaseFile', backref='release', lazy='dynamic')

    def __repr__(self):
        return f'<Release {self.package_id} {self.version}>'


class ReleaseFile(db.Model):
    __tablename__ = 'release_files'

    id = db.Column(db.Integer, primary_key=True)
    release_id = db.Column(db.Integer, db.ForeignKey('releases.id'), nullable=False)
    filename = db.Column(db.String(300), nullable=False)
    size = db.Column(db.Integer, default=0)
    filetype = db.Column(db.String(20))  # sdist or bdist_wheel
    python_version = db.Column(db.String(50))
    sha256_digest = db.Column(db.String(64))
    md5_digest = db.Column(db.String(32))
    blake2_256_digest = db.Column(db.String(64))
    upload_time = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<ReleaseFile {self.filename}>'


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(200), nullable=False, unique=True)
    name = db.Column(db.String(200))
    password_hash = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    maintained_packages = db.relationship('Maintainer', backref='user', lazy='dynamic')

    def __repr__(self):
        return f'<User {self.username}>'


class Maintainer(db.Model):
    __tablename__ = 'maintainers'

    id = db.Column(db.Integer, primary_key=True)
    package_id = db.Column(db.Integer, db.ForeignKey('packages.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    role = db.Column(db.String(50), default='Maintainer')

    def __repr__(self):
        return f'<Maintainer {self.user_id} -> {self.package_id}>'


class Classifier(db.Model):
    __tablename__ = 'classifiers'

    id = db.Column(db.Integer, primary_key=True)
    classifier = db.Column(db.String(500), nullable=False, unique=True)

    def __repr__(self):
        return f'<Classifier {self.classifier}>'
