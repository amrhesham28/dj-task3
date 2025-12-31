from django.db import models


class StudentInfo(models.Model):
    full_name = models.CharField(max_length=255)
    university_id = models.CharField(max_length=50, unique=True)
    age = models.PositiveIntegerField()
    date_of_birth = models.DateField()
    address = models.TextField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    photo = models.ImageField(
        upload_to='photos/', blank=True, null=True, default='photos/default.jpg')

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name_plural = "Student Information"
