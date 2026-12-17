"""
Django settings for webumkm project.
"""

from pathlib import Path
import os
import dj_database_url


# ==========================================================
# BASE DIRECTORY
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent


# ==========================================================
# SECURITY
# ==========================================================

SECRET_KEY = os.environ.get(
    'SECRET_KEY',
    'django-insecure-local-development-key'
)

DEBUG = os.environ.get(
    'DEBUG',
    'False'
).lower() == 'true'


ALLOWED_HOSTS = os.environ.get(
    'ALLOWED_HOSTS',
    'localhost,127.0.0.1,webgis-destinasi.ethiodeploy.app,webgis-destinasi.ethiodeploy.xyz'
).split(',')


# ==========================================================
# APPLICATIONS
# ==========================================================

INSTALLED_APPS = [

    'django.contrib.admin',

    'django.contrib.auth',

    'django.contrib.contenttypes',

    'django.contrib.sessions',

    'django.contrib.messages',

    'django.contrib.staticfiles',

    'petaindonesia',

    'gempabumi',

]


# ==========================================================
# MIDDLEWARE
# ==========================================================

MIDDLEWARE = [

    'django.middleware.security.SecurityMiddleware',

    'django.contrib.sessions.middleware.SessionMiddleware',

    'django.middleware.common.CommonMiddleware',

    'django.middleware.csrf.CsrfViewMiddleware',

    'django.contrib.auth.middleware.AuthenticationMiddleware',

    'django.contrib.messages.middleware.MessageMiddleware',

    'django.middleware.clickjacking.XFrameOptionsMiddleware',

]


# ==========================================================
# URL / WSGI
# ==========================================================

ROOT_URLCONF = 'webumkm.urls'

WSGI_APPLICATION = 'webumkm.wsgi.application'


# ==========================================================
# TEMPLATES
# ==========================================================

TEMPLATES = [

    {
        'BACKEND':
            'django.template.backends.django.DjangoTemplates',

        'DIRS': [
            BASE_DIR / 'templates'
        ],

        'APP_DIRS':
            True,

        'OPTIONS': {

            'context_processors': [

                'django.template.context_processors.request',

                'django.contrib.auth.context_processors.auth',

                'django.contrib.messages.context_processors.messages',

            ],

        },

    },

]


# ==============================
# DATABASE
# ==============================

if os.environ.get('DATABASE_URL'):

    # DATABASE EthioDeploy
    DATABASES = {
        'default': dj_database_url.config(
            conn_max_age=600,
            conn_health_checks=True,
        )
    }

else:

    # DATABASE lokal
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': os.environ.get(
                'DB_NAME',
                'webgis'
            ),
            'USER': os.environ.get(
                'DB_USER',
                'postgres'
            ),
            'PASSWORD': os.environ.get(
                'DB_PASSWORD',
                'Deden07'
            ),
            'HOST': os.environ.get(
                'DB_HOST',
                'localhost'
            ),
            'PORT': os.environ.get(
                'DB_PORT',
                '5432'
            ),
        }
    }

# ==========================================================
# PASSWORD VALIDATION
# ==========================================================

AUTH_PASSWORD_VALIDATORS = [

    {
        'NAME':
            'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },

    {
        'NAME':
            'django.contrib.auth.password_validation.MinimumLengthValidator',
    },

    {
        'NAME':
            'django.contrib.auth.password_validation.CommonPasswordValidator',
    },

    {
        'NAME':
            'django.contrib.auth.password_validation.NumericPasswordValidator',
    },

]


# ==========================================================
# INTERNATIONALIZATION
# ==========================================================

LANGUAGE_CODE = 'id'

TIME_ZONE = 'Asia/Jakarta'

USE_I18N = True

USE_TZ = True


# ==========================================================
# STATIC FILES
# ==========================================================

STATIC_URL = '/static/'

STATICFILES_DIRS = [

    BASE_DIR / 'static',

]

STATIC_ROOT = BASE_DIR / 'staticfiles'


# ==========================================================
# EMAIL
# ==========================================================

EMAIL_BACKEND = (
    'django.core.mail.backends.console.EmailBackend'
)


# ==========================================================
# SECURITY
# ==========================================================

SECURE_REFERRER_POLICY = (
    'strict-origin-when-cross-origin'
)


# ==========================================================
# LOGIN / LOGOUT
# ==========================================================

LOGIN_URL = '/login/'

LOGIN_REDIRECT_URL = '/dashboard/'

LOGOUT_REDIRECT_URL = '/login/'


# ==========================================================
# CSRF
# ==========================================================

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get(
        'CSRF_TRUSTED_ORIGINS',
        'https://webgis-destinasi.ethiodeploy.app,https://webgis-destinasi.ethiodeploy.xyz'
    ).split(',')
    if origin.strip()
]
SECURE_PROXY_SSL_HEADER = (
    'HTTP_X_FORWARDED_PROTO',
    'https'
)

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True


# ==========================================================
# DEFAULT PRIMARY KEY
# ==========================================================

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'