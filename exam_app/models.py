from django.db import models

class Teacher(models.Model):
    full_name = models.CharField(max_length=200)
    bio = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=100)
    price = models.IntegerField()
    teacher = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Lesson(models.Model):
    title = models.CharField(max_length=200)
    video_url = models.URLField('url/' , blank=True , null=True)
    duration = models.IntegerField()
    course = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Student(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(max_length=100 )

    def __str__(self):
        return self.full_name


class Enrollment(models.Model):
    student = models.CharField(max_length=200)
    course = models.CharField(max_length=100)
    enrolled_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.student