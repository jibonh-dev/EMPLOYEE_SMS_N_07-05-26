from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Department, Designation, Employee, Salary

FC = 'form-control'
FS = 'form-select'


class RegisterForm(UserCreationForm):
    role = forms.ChoiceField(choices=CustomUser.ROLE_CHOICES, widget=forms.Select(attrs={'class': FS}))

    class Meta:
        model = CustomUser
        fields = ['username', 'role', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields.values():
            if not f.widget.attrs.get('class'):
                f.widget.attrs['class'] = FC


class LoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': FC}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': FC}))


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': FC}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': FC}),
        }


class DesignationForm(forms.ModelForm):
    class Meta:
        model = Designation
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': FC}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': FC}),
        }


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['employee_id', 'full_name', 'email', 'phone', 'address',
                  'joining_date', 'profile_picture', 'department', 'designation', 'user']
        widgets = {
            'employee_id': forms.TextInput(attrs={'class': FC}),
            'full_name': forms.TextInput(attrs={'class': FC}),
            'email': forms.EmailInput(attrs={'class': FC}),
            'phone': forms.TextInput(attrs={'class': FC}),
            'address': forms.Textarea(attrs={'rows': 3, 'class': FC}),
            'joining_date': forms.DateInput(attrs={'type': 'date', 'class': FC}),
            'profile_picture': forms.FileInput(attrs={'class': FC}),
            'department': forms.Select(attrs={'class': FS}),
            'designation': forms.Select(attrs={'class': FS}),
            'user': forms.Select(attrs={'class': FS}),
        }


class SalaryForm(forms.ModelForm):
    class Meta:
        model = Salary
        fields = ['employee', 'basic_salary', 'hra_percent', 'da_percent',
                  'ta_percent', 'bonus', 'overtime_hours', 'salary_month']
        widgets = {
            'employee': forms.Select(attrs={'class': FS}),
            'basic_salary': forms.NumberInput(attrs={'class': FC}),
            'hra_percent': forms.NumberInput(attrs={'class': FC}),
            'da_percent': forms.NumberInput(attrs={'class': FC}),
            'ta_percent': forms.NumberInput(attrs={'class': FC}),
            'bonus': forms.NumberInput(attrs={'class': FC}),
            'overtime_hours': forms.NumberInput(attrs={'class': FC}),
            'salary_month': forms.DateInput(attrs={'type': 'date', 'class': FC}),
        }
