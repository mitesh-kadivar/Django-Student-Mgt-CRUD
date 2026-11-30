from django.db import models

# Create your models here.

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Student(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    LANGUAGE_CHOICES = [
        ('Python', 'Python'),
        ('Java', 'Java'),
        ('PHP', 'PHP'),
        ('JavaScript', 'JavaScript'),
        ('C++', 'C++'),
    ]

    enrollment_no = models.CharField(
        max_length=30,
        unique=True
    )

    name = models.CharField(max_length=150)

    email = models.EmailField(unique=True)

    mobile = models.CharField(max_length=15)

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    city = models.CharField(max_length=100)

    standard = models.PositiveSmallIntegerField()

    language = models.CharField(
        max_length=30,
        choices=LANGUAGE_CHOICES
    )

    # ForeignKey: One department has multiple students
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name='students'
    )

    # ManyToMany: One student can enroll in multiple courses
    courses = models.ManyToManyField(
        Course,
        related_name='students'
    )

    date_of_birth = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.enrollment_no})"
