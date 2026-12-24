from django.db import models

# Create your models here.

# class registrations(models.Model):
#     stno=models.CharField(max_length=255)
#     stname=models.CharField(max_length=255)
#     semail=models.EmailField(null=True)
#     dep=models.CharField(max_length=100)
#     sid=models.IntegerField(null=True)

#     def _str_(self):
#         return f"{self.username}"


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20)
    password = models.CharField(max_length=128)  # Storing hashed password

    def __str__(self):
        return self.name


from django.db import models

class Member(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    conformpassword=models.CharField(max_length=100)
    email = models.EmailField()

# class student_complaints(models.Model):
#     department = models.CharField(max_length=100)
#     year = models.CharField(max_length=20)

 

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name

from django.db import models

class Complaint(models.Model):
    
    student_id = models.CharField(max_length=20)
    student_name = models.CharField(max_length=100)
    department = models.CharField(max_length=10)
    year = models.CharField(max_length=10)
    complaint = models.TextField()

    def __str__(self):
        return f"Complaint from {self.student_name} ({self.student_id})"
