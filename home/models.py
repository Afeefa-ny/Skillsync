from django.db import models
from django.contrib.auth.models import User

class Skill(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='skills/', blank=True, null=True)

    def __str__(self):
        return self.name

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    skills = models.ManyToManyField(Skill)

    def __str__(self):
        return self.title

class Job(models.Model):
    job_title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    required_skills = models.ManyToManyField(Skill)
    salary = models.CharField(max_length=100)
    location = models.CharField(max_length=200, default="Unknown")

    def __str__(self):
        return self.job_title

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    resume = models.FileField(upload_to="resumes/", null=True, blank=True)

    def __str__(self):
        return self.name

class Profile(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    skill = models.CharField(max_length=200, default="")
    course = models.CharField(max_length=100, default="")
    profile_pic = models.ImageField(upload_to='profiles/', null=True, blank=True)

    def __str__(self):
        return self.full_name 
class ProfileRequest(models.Model):
    sender_name = models.CharField(max_length=100)
    sender_email = models.EmailField()
    receiver = models.ForeignKey(Profile, on_delete=models.CASCADE)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request to {self.receiver.full_name}"
