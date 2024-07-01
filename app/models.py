from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

class Instruction(models.Model):
    instruction = models.TextField()

class Image(models.Model):
    image_file = models.ImageField(upload_to='')
    description = models.TextField()

class Audio(models.Model):
    audio_file = models.FileField(upload_to='')

class UserManager(BaseUserManager):
    def create_user(self, email, username, password=None):
        if not email:
            raise ValueError('Users must have an email address')
        if not username:
            raise ValueError('Users must have a username')
        user = self.model(email=self.normalize_email(email), username=username)
        user.set_password(password)
        user.save(using=self._db)
        return user

class User(AbstractBaseUser):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=255, unique=True)
    objects = UserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
