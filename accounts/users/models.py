from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    class Role(models.TextChoices):

        ADMIN='admin', 'Admin',
        STUDENT='student', 'Student',
        LECTURER='lecturer', 'Lecturer',
     

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.STUDENT)
    email_verified = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    def is_admin(self):
        return self.role == 'admin'
    def is_student(self):
        return self.role == 'student'
    def is_lecturer(self):
        return self.role == 'lecturer'