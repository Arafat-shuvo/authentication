from django.db import models


class StudentModel(models.Model):
    GENDER_TYPES = [
        ("male", "Male"),
        ("female", "Female"),
        ("others", "Others"),
    ]
    gender = models.CharField(max_length=20, choices=GENDER_TYPES)
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField(max_length=100)
    student_phone = models.CharField(max_length=15)
    student_address = models.TextField()
    image = models.ImageField(upload_to="images/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.student_name
