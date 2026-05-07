import django_filters
from django import forms
from .models import Salary, Department, Designation

FC = 'form-control form-control-sm'
FS = 'form-select form-select-sm'


class SalaryFilter(django_filters.FilterSet):
    employee__full_name = django_filters.CharFilter(
        lookup_expr='icontains', label='Employee Name',
        widget=forms.TextInput(attrs={'class': FC, 'placeholder': 'Search name...'}))
    employee__department = django_filters.ModelChoiceFilter(
        queryset=Department.objects.all(), label='Department',
        widget=forms.Select(attrs={'class': FS}))
    employee__designation = django_filters.ModelChoiceFilter(
        queryset=Designation.objects.all(), label='Designation',
        widget=forms.Select(attrs={'class': FS}))
    salary_month__year = django_filters.NumberFilter(
        field_name='salary_month', lookup_expr='year', label='Year',
        widget=forms.NumberInput(attrs={'class': FC, 'placeholder': 'e.g. 2024'}))
    salary_month__month = django_filters.NumberFilter(
        field_name='salary_month', lookup_expr='month', label='Month (1-12)',
        widget=forms.NumberInput(attrs={'class': FC, 'placeholder': '1-12'}))

    class Meta:
        model = Salary
        fields = ['employee__full_name', 'employee__department', 'employee__designation',
                  'salary_month__year', 'salary_month__month']
