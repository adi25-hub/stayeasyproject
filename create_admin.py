import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stayease.settings')
django.setup()

from accounts.models import User

# Create superuser if not exists
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        email='admin@stayease.com',
        password='admin123'
    )
    print("Superuser created successfully!")
    print("Username: admin")
    print("Password: admin123")
else:
    print("Superuser 'admin' already exists!")
    # Reset password
    user = User.objects.get(username='admin')
    user.set_password('admin123')
    user.save()
    print("Password reset to: admin123")
