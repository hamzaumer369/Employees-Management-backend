from django.db import models

# Create your models here.



class Employee(models.Model):

    class Department(models.TextChoices):
        HR = "HR", "Human Resources"
        IT = "IT", "Information Technology"
        FINANCE = "FINANCE", "Finance"
        SALES = "SALES", "Sales"
        MARKETING = "MARKETING", "Marketing"

    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)

    department = models.CharField(
        max_length=50,
        choices=Department.choices
    )

    position = models.CharField(max_length=255)

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    date_joined = models.DateField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name