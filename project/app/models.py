from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):  # Extending Django's default user model
    phone_number = models.CharField(max_length=15, unique=True)


class FileUpload(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    file = models.FileField(upload_to='uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.file.name}"