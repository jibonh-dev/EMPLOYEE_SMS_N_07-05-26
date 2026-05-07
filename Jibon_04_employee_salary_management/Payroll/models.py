from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    ROLE_CHOICES = [('admin', 'Admin'), ('employee', 'Employee')]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='employee')

    def is_admin(self):
        return self.role == 'admin'


class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Designation(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='employee_profile')
    employee_id = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.TextField(blank=True)
    joining_date = models.DateField()
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    designation = models.ForeignKey(Designation, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.full_name


class Salary(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='salaries')
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2)
    hra_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    da_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    ta_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    bonus = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    overtime_hours = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    salary_month = models.DateField()

    @property
    def hra(self):
        return (self.hra_percent / 100) * self.basic_salary

    @property
    def da(self):
        return (self.da_percent / 100) * self.basic_salary

    @property
    def ta(self):
        return (self.ta_percent / 100) * self.basic_salary

    @property
    def overtime(self):
        return self.overtime_hours * 100

    @property
    def gross_salary(self):
        return self.basic_salary + self.hra + self.da + self.ta + self.bonus + self.overtime

    def __str__(self):
        return f"{self.employee.full_name} - {self.salary_month}"
