import hashlib
import random
import string
from datetime import datetime, timedelta
from models import Package, Release, ReleaseFile, User, Maintainer, Classifier


def _hash(s):
    return hashlib.sha256(s.encode()).hexdigest()


def _fake_hash(length=64):
    return ''.join(random.choices('0123456789abcdef', k=length))


PACKAGES_DATA = [
    {"name": "Flask", "version": "3.1.3", "summary": "A simple framework for building complex web applications.", "author": "Pallets", "license": "BSD-3-Clause", "requires_python": ">=3.9", "stars": 71524, "forks": 16844, "source_url": "https://github.com/pallets/flask/", "keywords": "web framework wsgi", "classifiers": ["Development Status :: 5 - Production/Stable", "Framework :: Flask", "Environment :: Web Environment", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP :: Dynamic Content"]},
    {"name": "Django", "version": "5.1.4", "summary": "A high-level Python web framework that encourages rapid development.", "author": "Django Software Foundation", "license": "BSD-3-Clause", "requires_python": ">=3.10", "stars": 81200, "forks": 32100, "source_url": "https://github.com/django/django/", "keywords": "web framework orm", "classifiers": ["Development Status :: 5 - Production/Stable", "Framework :: Django", "Environment :: Web Environment", "Intended Audience :: Developers", "Programming Language :: Python"]},
    {"name": "requests", "version": "2.32.3", "summary": "Python HTTP for Humans.", "author": "Kenneth Reitz", "license": "Apache-2.0", "requires_python": ">=3.8", "stars": 52400, "forks": 9300, "source_url": "https://github.com/psf/requests/", "keywords": "http client web", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "numpy", "version": "2.2.1", "summary": "Fundamental package for array computing in Python.", "author": "NumPy Developers", "license": "BSD-3-Clause", "requires_python": ">=3.10", "stars": 28500, "forks": 10200, "source_url": "https://github.com/numpy/numpy/", "keywords": "array math science", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Science/Research", "Programming Language :: Python", "Topic :: Scientific/Engineering"]},
    {"name": "pandas", "version": "2.2.3", "summary": "Powerful data structures for data analysis.", "author": "The Pandas Development Team", "license": "BSD-3-Clause", "requires_python": ">=3.9", "stars": 44200, "forks": 17800, "source_url": "https://github.com/pandas-dev/pandas/", "keywords": "data analysis statistics", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Science/Research", "Programming Language :: Python", "Topic :: Scientific/Engineering"]},
    {"name": "scipy", "version": "1.14.1", "summary": "Fundamental algorithms for scientific computing in Python.", "author": "SciPy Developers", "license": "BSD-3-Clause", "requires_python": ">=3.10", "stars": 13200, "forks": 5200, "source_url": "https://github.com/scipy/scipy/", "keywords": "science math optimization", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Science/Research", "Programming Language :: Python", "Topic :: Scientific/Engineering"]},
    {"name": "matplotlib", "version": "3.9.3", "summary": "Python plotting package.", "author": "Matplotlib Development Team", "license": "PSF-2.0", "requires_python": ">=3.9", "stars": 20800, "forks": 7700, "source_url": "https://github.com/matplotlib/matplotlib/", "keywords": "plotting visualization charts", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Science/Research", "Programming Language :: Python", "Topic :: Scientific/Engineering :: Visualization"]},
    {"name": "fastapi", "version": "0.115.6", "summary": "FastAPI framework, high performance, easy to learn.", "author": "Sebastian Ramirez", "license": "MIT", "requires_python": ">=3.8", "stars": 79200, "forks": 6800, "source_url": "https://github.com/fastapi/fastapi/", "keywords": "web api async rest", "classifiers": ["Development Status :: 4 - Beta", "Framework :: FastAPI", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "SQLAlchemy", "version": "2.0.36", "summary": "Database Abstraction Library.", "author": "Mike Bayer", "license": "MIT", "requires_python": ">=3.7", "stars": 9800, "forks": 1500, "source_url": "https://github.com/sqlalchemy/sqlalchemy/", "keywords": "database orm sql", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Database"]},
    {"name": "celery", "version": "5.4.0", "summary": "Distributed Task Queue.", "author": "Ask Solem", "license": "BSD-3-Clause", "requires_python": ">=3.8", "stars": 25200, "forks": 4700, "source_url": "https://github.com/celery/celery/", "keywords": "task queue distributed", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development"]},
    {"name": "pytest", "version": "8.3.4", "summary": "Simple powerful testing with Python.", "author": "Holger Krekel", "license": "MIT", "requires_python": ">=3.8", "stars": 12500, "forks": 2600, "source_url": "https://github.com/pytest-dev/pytest/", "keywords": "testing test unittest", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Testing"]},
    {"name": "black", "version": "24.10.0", "summary": "The uncompromising code formatter.", "author": "Lukasz Langa", "license": "MIT", "requires_python": ">=3.9", "stars": 39800, "forks": 2500, "source_url": "https://github.com/psf/black/", "keywords": "formatter code style", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Quality Assurance"]},
    {"name": "mypy", "version": "1.13.0", "summary": "Optional static typing for Python.", "author": "Jukka Lehtosalo", "license": "MIT", "requires_python": ">=3.8", "stars": 18900, "forks": 2800, "source_url": "https://github.com/python/mypy/", "keywords": "typing static analysis", "classifiers": ["Development Status :: 4 - Beta", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development"]},
    {"name": "pydantic", "version": "2.10.3", "summary": "Data validation using Python type annotations.", "author": "Samuel Colvin", "license": "MIT", "requires_python": ">=3.8", "stars": 21500, "forks": 1900, "source_url": "https://github.com/pydantic/pydantic/", "keywords": "validation data pydantic", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Libraries"]},
    {"name": "httpx", "version": "0.28.1", "summary": "The next generation HTTP client.", "author": "Tom Christie", "license": "BSD-3-Clause", "requires_python": ">=3.8", "stars": 13600, "forks": 850, "source_url": "https://github.com/encode/httpx/", "keywords": "http client async", "classifiers": ["Development Status :: 4 - Beta", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "uvicorn", "version": "0.34.0", "summary": "The lightning-fast ASGI server.", "author": "Tom Christie", "license": "BSD-3-Clause", "requires_python": ">=3.8", "stars": 8600, "forks": 750, "source_url": "https://github.com/encode/uvicorn/", "keywords": "asgi server http", "classifiers": ["Development Status :: 4 - Beta", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "gunicorn", "version": "23.0.0", "summary": "WSGI HTTP Server for UNIX.", "author": "Benoit Chesneau", "license": "MIT", "requires_python": ">=3.7", "stars": 9900, "forks": 1800, "source_url": "https://github.com/benoitc/gunicorn/", "keywords": "wsgi server http", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "boto3", "version": "1.35.86", "summary": "The AWS SDK for Python.", "author": "Amazon Web Services", "license": "Apache-2.0", "requires_python": ">=3.8", "stars": 9200, "forks": 1900, "source_url": "https://github.com/boto/boto3/", "keywords": "aws amazon cloud", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet"]},
    {"name": "tensorflow", "version": "2.18.0", "summary": "TensorFlow is an open source machine learning framework.", "author": "Google Inc.", "license": "Apache-2.0", "requires_python": ">=3.9", "stars": 187000, "forks": 74200, "source_url": "https://github.com/tensorflow/tensorflow/", "keywords": "machine learning deep learning", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Science/Research", "Programming Language :: Python", "Topic :: Scientific/Engineering :: Artificial Intelligence"]},
    {"name": "torch", "version": "2.5.1", "summary": "Tensors and Dynamic neural networks in Python.", "author": "PyTorch Team", "license": "BSD-3-Clause", "requires_python": ">=3.9", "stars": 85300, "forks": 23000, "source_url": "https://github.com/pytorch/pytorch/", "keywords": "pytorch machine learning neural network", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Science/Research", "Programming Language :: Python", "Topic :: Scientific/Engineering :: Artificial Intelligence"]},
    {"name": "scikit-learn", "version": "1.6.0", "summary": "A set of python modules for machine learning.", "author": "scikit-learn developers", "license": "BSD-3-Clause", "requires_python": ">=3.9", "stars": 60800, "forks": 25600, "source_url": "https://github.com/scikit-learn/scikit-learn/", "keywords": "machine learning classification", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Science/Research", "Programming Language :: Python", "Topic :: Scientific/Engineering :: Artificial Intelligence"]},
    {"name": "Pillow", "version": "11.0.0", "summary": "Python Imaging Library (Fork).", "author": "Jeffrey A. Clark", "license": "MIT-CMU", "requires_python": ">=3.9", "stars": 12600, "forks": 2200, "source_url": "https://github.com/python-pillow/Pillow/", "keywords": "image processing pil", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Multimedia :: Graphics"]},
    {"name": "beautifulsoup4", "version": "4.12.3", "summary": "Screen-scraping library.", "author": "Leonard Richardson", "license": "MIT", "requires_python": ">=3.6", "stars": 0, "forks": 0, "source_url": "https://code.launchpad.net/beautifulsoup", "keywords": "html parser scraping", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Text Processing :: Markup :: HTML"]},
    {"name": "Scrapy", "version": "2.12.0", "summary": "A high-level Web Crawling and Scraping framework.", "author": "Scrapy developers", "license": "BSD-3-Clause", "requires_python": ">=3.8", "stars": 53400, "forks": 10600, "source_url": "https://github.com/scrapy/scrapy/", "keywords": "scraping crawling spider", "classifiers": ["Development Status :: 5 - Production/Stable", "Framework :: Scrapy", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "redis", "version": "5.2.1", "summary": "Python client for Redis database.", "author": "Redis Inc.", "license": "MIT", "requires_python": ">=3.8", "stars": 12800, "forks": 2500, "source_url": "https://github.com/redis/redis-py/", "keywords": "redis database cache", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Database"]},
    {"name": "click", "version": "8.1.8", "summary": "Composable command line interface toolkit.", "author": "Pallets", "license": "BSD-3-Clause", "requires_python": ">=3.7", "stars": 15800, "forks": 1400, "source_url": "https://github.com/pallets/click/", "keywords": "cli command line", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Libraries"]},
    {"name": "rich", "version": "13.9.4", "summary": "Render rich text, tables, progress bars, syntax highlighting, markdown.", "author": "Will McGugan", "license": "MIT", "requires_python": ">=3.8", "stars": 50600, "forks": 1700, "source_url": "https://github.com/Textualize/rich/", "keywords": "terminal console ansi", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Terminals"]},
    {"name": "typer", "version": "0.15.1", "summary": "Build great CLIs. Easy to code. Based on Python type hints.", "author": "Sebastian Ramirez", "license": "MIT", "requires_python": ">=3.7", "stars": 16500, "forks": 700, "source_url": "https://github.com/fastapi/typer/", "keywords": "cli command line type hints", "classifiers": ["Development Status :: 4 - Beta", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Libraries"]},
    {"name": "poetry", "version": "1.8.5", "summary": "Python dependency management and packaging made easy.", "author": "Sebastien Eustace", "license": "MIT", "requires_python": ">=3.8", "stars": 31800, "forks": 2300, "source_url": "https://github.com/python-poetry/poetry/", "keywords": "packaging dependency management", "classifiers": ["Development Status :: 4 - Beta", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Build Tools"]},
    {"name": "setuptools", "version": "75.6.0", "summary": "Easily download, build, install, upgrade, and uninstall Python packages.", "author": "Python Packaging Authority", "license": "MIT", "requires_python": ">=3.9", "stars": 2400, "forks": 1200, "source_url": "https://github.com/pypa/setuptools/", "keywords": "packaging distutils build", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Build Tools"]},
    {"name": "wheel", "version": "0.45.1", "summary": "A built-package format for Python.", "author": "Daniel Holth", "license": "MIT", "requires_python": ">=3.8", "stars": 500, "forks": 150, "source_url": "https://github.com/pypa/wheel/", "keywords": "wheel packaging", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Build Tools"]},
    {"name": "pip", "version": "24.3.1", "summary": "The PyPA recommended tool for installing Python packages.", "author": "The pip developers", "license": "MIT", "requires_python": ">=3.8", "stars": 9600, "forks": 3100, "source_url": "https://github.com/pypa/pip/", "keywords": "pip install package manager", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Build Tools"]},
    {"name": "virtualenv", "version": "20.28.0", "summary": "Virtual Python Environment builder.", "author": "Bernat Gabor", "license": "MIT", "requires_python": ">=3.8", "stars": 4800, "forks": 1000, "source_url": "https://github.com/pypa/virtualenv/", "keywords": "virtualenv environment", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development"]},
    {"name": "tox", "version": "4.23.2", "summary": "tox is a generic virtualenv management and test command line tool.", "author": "Bernat Gabor", "license": "MIT", "requires_python": ">=3.8", "stars": 3700, "forks": 500, "source_url": "https://github.com/tox-dev/tox/", "keywords": "testing virtualenv tox", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Testing"]},
    {"name": "Sphinx", "version": "8.1.3", "summary": "Python documentation generator.", "author": "Georg Brandl", "license": "BSD-2-Clause", "requires_python": ">=3.10", "stars": 6600, "forks": 2000, "source_url": "https://github.com/sphinx-doc/sphinx/", "keywords": "documentation generator rst", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Documentation"]},
    {"name": "Jinja2", "version": "3.1.5", "summary": "A small but fast and easy to use stand-alone template engine.", "author": "Pallets", "license": "BSD-3-Clause", "requires_python": ">=3.7", "stars": 10500, "forks": 1600, "source_url": "https://github.com/pallets/jinja/", "keywords": "template jinja html", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Text Processing :: Markup :: HTML"]},
    {"name": "Werkzeug", "version": "3.1.3", "summary": "The comprehensive WSGI web application library.", "author": "Pallets", "license": "BSD-3-Clause", "requires_python": ">=3.9", "stars": 6800, "forks": 1700, "source_url": "https://github.com/pallets/werkzeug/", "keywords": "wsgi web http", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "MarkupSafe", "version": "3.0.2", "summary": "Safely add untrusted strings to HTML/XML markup.", "author": "Pallets", "license": "BSD-3-Clause", "requires_python": ">=3.9", "stars": 640, "forks": 160, "source_url": "https://github.com/pallets/markupsafe/", "keywords": "html xml escape markup", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Text Processing :: Markup :: HTML"]},
    {"name": "itsdangerous", "version": "2.2.0", "summary": "Safely pass data to untrusted environments and back.", "author": "Pallets", "license": "BSD-3-Clause", "requires_python": ">=3.8", "stars": 2900, "forks": 230, "source_url": "https://github.com/pallets/itsdangerous/", "keywords": "security signing serialization", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Security"]},
    {"name": "cryptography", "version": "44.0.0", "summary": "Cryptographic recipes and primitives for Python.", "author": "The Python Cryptographic Authority", "license": "Apache-2.0", "requires_python": ">=3.7", "stars": 6800, "forks": 1500, "source_url": "https://github.com/pyca/cryptography/", "keywords": "cryptography encryption security", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Security :: Cryptography"]},
    {"name": "paramiko", "version": "3.5.0", "summary": "SSH2 protocol library.", "author": "Jeff Forcier", "license": "LGPL-2.1", "requires_python": ">=3.6", "stars": 9200, "forks": 2000, "source_url": "https://github.com/paramiko/paramiko/", "keywords": "ssh sftp networking", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet"]},
    {"name": "fabric", "version": "3.2.2", "summary": "High level SSH command execution.", "author": "Jeff Forcier", "license": "BSD-2-Clause", "requires_python": ">=3.6", "stars": 14900, "forks": 1900, "source_url": "https://github.com/fabric/fabric/", "keywords": "ssh deployment automation", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: System :: Systems Administration"]},
    {"name": "aiohttp", "version": "3.11.11", "summary": "Async http client/server framework.", "author": "aio-libs contributors", "license": "Apache-2.0", "requires_python": ">=3.9", "stars": 15300, "forks": 2000, "source_url": "https://github.com/aio-libs/aiohttp/", "keywords": "async http client server", "classifiers": ["Development Status :: 5 - Production/Stable", "Framework :: AsyncIO", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "trio", "version": "0.27.0", "summary": "A friendly Python library for async concurrency and I/O.", "author": "Nathaniel J. Smith", "license": "MIT", "requires_python": ">=3.9", "stars": 6200, "forks": 350, "source_url": "https://github.com/python-trio/trio/", "keywords": "async io concurrency", "classifiers": ["Development Status :: 4 - Beta", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: System :: Networking"]},
    {"name": "httpcore", "version": "1.0.7", "summary": "A minimal low-level HTTP client.", "author": "Tom Christie", "license": "BSD-3-Clause", "requires_python": ">=3.8", "stars": 450, "forks": 100, "source_url": "https://github.com/encode/httpcore/", "keywords": "http networking", "classifiers": ["Development Status :: 4 - Beta", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "starlette", "version": "0.41.3", "summary": "The little ASGI library that shines.", "author": "Tom Christie", "license": "BSD-3-Clause", "requires_python": ">=3.8", "stars": 10400, "forks": 900, "source_url": "https://github.com/encode/starlette/", "keywords": "asgi web framework", "classifiers": ["Development Status :: 4 - Beta", "Framework :: AsyncIO", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Internet :: WWW/HTTP"]},
    {"name": "alembic", "version": "1.14.0", "summary": "A database migration tool for SQLAlchemy.", "author": "Mike Bayer", "license": "MIT", "requires_python": ">=3.8", "stars": 2800, "forks": 250, "source_url": "https://github.com/sqlalchemy/alembic/", "keywords": "database migration sqlalchemy", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Database"]},
    {"name": "marshmallow", "version": "3.23.2", "summary": "A lightweight library for converting complex datatypes.", "author": "Steven Loria", "license": "MIT", "requires_python": ">=3.9", "stars": 7000, "forks": 620, "source_url": "https://github.com/marshmallow-code/marshmallow/", "keywords": "serialization deserialization validation", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Libraries"]},
    {"name": "attrs", "version": "24.3.0", "summary": "Classes Without Boilerplate.", "author": "Hynek Schlawack", "license": "MIT", "requires_python": ">=3.8", "stars": 5300, "forks": 370, "source_url": "https://github.com/python-attrs/attrs/", "keywords": "class boilerplate", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Libraries"]},
    {"name": "docker", "version": "7.1.0", "summary": "A Python library for the Docker Engine API.", "author": "Docker, Inc.", "license": "Apache-2.0", "requires_python": ">=3.8", "stars": 6900, "forks": 1700, "source_url": "https://github.com/docker/docker-py/", "keywords": "docker container", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development"]},
    {"name": "pytest-cov", "version": "6.0.0", "summary": "Pytest plugin for measuring coverage.", "author": "Marc Schlaich", "license": "MIT", "requires_python": ">=3.9", "stars": 1800, "forks": 220, "source_url": "https://github.com/pytest-dev/pytest-cov/", "keywords": "testing coverage pytest", "classifiers": ["Development Status :: 5 - Production/Stable", "Framework :: Pytest", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Testing"]},
    {"name": "flake8", "version": "7.1.1", "summary": "The modular source code checker.", "author": "Tarek Ziade", "license": "MIT", "requires_python": ">=3.8", "stars": 3400, "forks": 300, "source_url": "https://github.com/PyCQA/flake8/", "keywords": "linting pep8 pyflakes", "classifiers": ["Development Status :: 5 - Production/Stable", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Quality Assurance"]},
    {"name": "ruff", "version": "0.8.4", "summary": "An extremely fast Python linter and code formatter.", "author": "Astral Software Inc.", "license": "MIT", "requires_python": ">=3.7", "stars": 34500, "forks": 1100, "source_url": "https://github.com/astral-sh/ruff/", "keywords": "linting formatter fast", "classifiers": ["Development Status :: 4 - Beta", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Software Development :: Quality Assurance"]},
    {"name": "sqlmodel", "version": "0.0.22", "summary": "SQL databases in Python, designed for simplicity.", "author": "Sebastian Ramirez", "license": "MIT", "requires_python": ">=3.7", "stars": 14800, "forks": 650, "source_url": "https://github.com/fastapi/sqlmodel/", "keywords": "sql orm pydantic fastapi", "classifiers": ["Development Status :: 4 - Beta", "Framework :: FastAPI", "Intended Audience :: Developers", "Programming Language :: Python", "Topic :: Database"]},
    {"name": "polars", "version": "1.17.1", "summary": "Blazingly fast DataFrame library.", "author": "Ritchie Vink", "license": "MIT", "requires_python": ">=3.9", "stars": 31200, "forks": 1900, "source_url": "https://github.com/pola-rs/polars/", "keywords": "dataframe data fast rust", "classifiers": ["Development Status :: 4 - Beta", "Intended Audience :: Science/Research", "Programming Language :: Python", "Topic :: Scientific/Engineering"]},
]

DESCRIPTIONS = {
    "Flask": "# Flask\n\nFlask is a lightweight WSGI web application framework. It is designed to make getting started quick and easy, with the ability to scale up to complex applications.\n\n## A Simple Example\n\n```python\nfrom flask import Flask\n\napp = Flask(__name__)\n\n@app.route('/')\ndef hello():\n    return 'Hello, World!'\n```\n\n## Installation\n\n```\npip install Flask\n```",
    "Django": "# Django\n\nDjango is a high-level Python web framework that encourages rapid development and clean, pragmatic design.\n\nBuilt by experienced developers, it takes care of much of the hassle of web development, so you can focus on writing your app without needing to reinvent the wheel.\n\n## Features\n\n- ORM with migrations\n- Admin interface\n- URL routing\n- Template engine\n- Authentication system",
    "requests": "# Requests\n\nRequests is a simple, yet elegant, HTTP library for Python.\n\n```python\nimport requests\n\nr = requests.get('https://api.github.com/user', auth=('user', 'pass'))\nr.status_code  # 200\nr.headers['content-type']  # 'application/json; charset=utf8'\n```\n\nRequests allows you to send HTTP/1.1 requests extremely easily.",
    "numpy": "# NumPy\n\nNumPy is the fundamental package for scientific computing with Python. It provides:\n\n- A powerful N-dimensional array object\n- Sophisticated broadcasting functions\n- Tools for integrating C/C++ and Fortran code\n- Useful linear algebra, Fourier transform, and random number capabilities",
    "pandas": "# pandas\n\npandas is a fast, powerful, flexible and easy to use open source data analysis and manipulation tool, built on top of Python.\n\n## Main Features\n\n- DataFrame object for data manipulation with integrated indexing\n- Tools for reading and writing data between in-memory data structures and different file formats\n- Data alignment and integrated handling of missing data",
    "fastapi": "# FastAPI\n\nFastAPI is a modern, fast (high-performance), web framework for building APIs with Python based on standard Python type hints.\n\n## Key Features\n\n- **Fast**: Very high performance, on par with NodeJS and Go\n- **Fast to code**: Increase the speed to develop features by about 200% to 300%\n- **Fewer bugs**: Reduce about 40% of human induced errors\n- **Intuitive**: Great editor support with completion everywhere",
    "pytest": "# pytest\n\nThe pytest framework makes it easy to write small, readable tests, and can scale to support complex functional testing.\n\n```python\ndef test_answer():\n    assert inc(3) == 5\n```\n\n## Features\n\n- Detailed info on failing assert statements\n- Auto-discovery of test modules and functions\n- Modular fixtures for managing small or parametrized long-lived test resources",
}


def _gen_versions(base_version, count=5):
    """Generate a list of version strings going backwards from base_version."""
    parts = base_version.replace('rc', '.').replace('a', '.').replace('b', '.').split('.')
    major, minor = int(parts[0]), int(parts[1])
    patch = int(parts[2]) if len(parts) > 2 else 0

    versions = [base_version]
    for i in range(1, count):
        patch -= 1
        if patch < 0:
            minor -= 1
            patch = random.randint(0, 5)
        if minor < 0:
            major -= 1
            minor = random.randint(0, 3)
            patch = random.randint(0, 9)
        if major < 0:
            break
        versions.append(f"{major}.{minor}.{patch}")
    return versions


def seed_database(db):
    """Seed the database with realistic PyPI data."""
    from flask import current_app

    # Create classifiers
    classifier_strings = [
        "Development Status :: 1 - Planning",
        "Development Status :: 2 - Pre-Alpha",
        "Development Status :: 3 - Alpha",
        "Development Status :: 4 - Beta",
        "Development Status :: 5 - Production/Stable",
        "Development Status :: 6 - Mature",
        "Environment :: Console",
        "Environment :: Web Environment",
        "Environment :: Other Environment",
        "Framework :: Flask",
        "Framework :: Django",
        "Framework :: FastAPI",
        "Framework :: Pytest",
        "Framework :: Scrapy",
        "Framework :: AsyncIO",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Intended Audience :: System Administrators",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "License :: OSI Approved :: BSD License",
        "License :: OSI Approved :: Apache Software License",
        "License :: OSI Approved :: GNU General Public License v3 (GPLv3)",
        "Natural Language :: English",
        "Operating System :: OS Independent",
        "Operating System :: POSIX :: Linux",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: MacOS",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Internet",
        "Topic :: Internet :: WWW/HTTP",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "Topic :: Internet :: WWW/HTTP :: WSGI",
        "Topic :: Internet :: WWW/HTTP :: WSGI :: Application",
        "Topic :: Software Development",
        "Topic :: Software Development :: Libraries",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Software Development :: Libraries :: Application Frameworks",
        "Topic :: Software Development :: Testing",
        "Topic :: Software Development :: Quality Assurance",
        "Topic :: Software Development :: Build Tools",
        "Topic :: Database",
        "Topic :: Scientific/Engineering",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Visualization",
        "Topic :: Security",
        "Topic :: Security :: Cryptography",
        "Topic :: System :: Systems Administration",
        "Topic :: System :: Networking",
        "Topic :: Text Processing :: Markup :: HTML",
        "Topic :: Terminals",
        "Topic :: Multimedia :: Graphics",
        "Topic :: Documentation",
        "Typing :: Typed",
    ]

    for cs in classifier_strings:
        db.session.add(Classifier(classifier=cs))
    db.session.flush()

    # Create users
    users_data = [
        ("testuser", "test123", "testuser@example.com", "Test User"),
        ("admin", "admin123", "admin@pypi.org", "Admin User"),
        ("guido", "guido123", "guido@python.org", "Guido van Rossum"),
        ("armin", "armin123", "armin@palletsprojects.com", "Armin Ronacher"),
        ("kennethreitz", "kenneth123", "kenneth@reitz.org", "Kenneth Reitz"),
    ]
    users = []
    for uname, pwd, email, name in users_data:
        u = User(username=uname, email=email, name=name, password_hash=_hash(pwd))
        db.session.add(u)
        users.append(u)
    db.session.flush()

    # Create packages
    base_date = datetime(2024, 1, 1)
    for i, pdata in enumerate(PACKAGES_DATA):
        name = pdata['name']
        normalized = name.lower().replace('-', '-').replace('_', '-').replace('.', '-')

        desc = DESCRIPTIONS.get(name, f"# {name}\n\n{pdata['summary']}\n\n## Installation\n\n```\npip install {name}\n```\n\n## Usage\n\nSee the documentation for detailed usage instructions.")

        pkg = Package(
            name=name,
            normalized_name=normalized,
            version=pdata['version'],
            summary=pdata['summary'],
            description=desc,
            author=pdata['author'],
            author_email=f"contact@{normalized}.org",
            license=pdata['license'],
            requires_python=pdata['requires_python'],
            homepage_url=pdata.get('source_url', ''),
            source_url=pdata.get('source_url', ''),
            documentation_url=f"https://{normalized}.readthedocs.io/",
            classifiers_json=__import__('json').dumps(pdata['classifiers']),
            keywords=pdata.get('keywords', ''),
            created_at=base_date - timedelta(days=random.randint(100, 2000)),
            updated_at=base_date + timedelta(days=random.randint(0, 350)),
            downloads_count=random.randint(100000, 50000000),
            stars=pdata.get('stars', random.randint(100, 5000)),
            forks=pdata.get('forks', random.randint(50, 2000)),
            open_issues=random.randint(10, 500),
            open_prs=random.randint(5, 100),
            provides_extra=pdata.get('provides_extra', ''),
        )
        db.session.add(pkg)
        db.session.flush()

        # Create releases
        versions = _gen_versions(pdata['version'], count=random.randint(4, 8))
        for vi, ver in enumerate(versions):
            days_back = vi * random.randint(60, 180)
            rel = Release(
                package_id=pkg.id,
                version=ver,
                upload_time=base_date + timedelta(days=350 - days_back),
                is_prerelease='rc' in ver or 'a' in ver or 'b' in ver,
                python_requires=pdata['requires_python'],
            )
            db.session.add(rel)
            db.session.flush()

            # Add files for each release
            norm_filename = normalized.replace('-', '_')
            sdist_size = random.randint(50000, 2000000)
            wheel_size = random.randint(30000, 500000)

            sdist = ReleaseFile(
                release_id=rel.id,
                filename=f"{norm_filename}-{ver}.tar.gz",
                size=sdist_size,
                filetype='sdist',
                python_version='source',
                sha256_digest=_fake_hash(64),
                md5_digest=_fake_hash(32),
                blake2_256_digest=_fake_hash(64),
                upload_time=rel.upload_time,
            )
            wheel = ReleaseFile(
                release_id=rel.id,
                filename=f"{norm_filename}-{ver}-py3-none-any.whl",
                size=wheel_size,
                filetype='bdist_wheel',
                python_version='py3',
                sha256_digest=_fake_hash(64),
                md5_digest=_fake_hash(32),
                blake2_256_digest=_fake_hash(64),
                upload_time=rel.upload_time,
            )
            db.session.add(sdist)
            db.session.add(wheel)

        # Assign maintainer
        user_idx = i % len(users)
        db.session.add(Maintainer(package_id=pkg.id, user_id=users[user_idx].id, role='Owner'))

    db.session.commit()
