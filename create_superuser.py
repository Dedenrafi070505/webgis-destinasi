import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'webumkm.settings')

django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

username = os.environ.get('DJANGO_SUPERUSER_USERNAME')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')

if username and password:

    user, created = User.objects.get_or_create(
        username=username,
        defaults={
            'email': email or '',
            'is_staff': True,
            'is_superuser': True,
            'is_active': True,
        }
    )

    if created:
        user.set_password(password)
        user.save()

        print(f'Superuser {username} berhasil dibuat.')

    else:
        print(f'Superuser {username} sudah ada.')