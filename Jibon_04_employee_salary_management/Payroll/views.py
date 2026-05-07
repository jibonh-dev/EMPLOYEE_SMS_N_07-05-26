from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse
from .models import Department, Designation, Employee, Salary
from .forms import RegisterForm, LoginForm, DepartmentForm, DesignationForm, EmployeeForm, SalaryForm
from .filters import SalaryFilter


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_admin():
            messages.error(request, 'Access denied.')
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return login_required(wrapper)


def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Account created. Please login.')
        return redirect('login')
    return render(request, 'auth/register.html', {'form': form})


def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = authenticate(request,
                            username=form.cleaned_data['username'],
                            password=form.cleaned_data['password'])
        if user:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Invalid credentials.')
    return render(request, 'auth/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    if request.user.is_admin():
        context = {
            'dept_count': Department.objects.count(),
            'desig_count': Designation.objects.count(),
            'emp_count': Employee.objects.count(),
            'salary_count': Salary.objects.count(),
        }
        return render(request, 'dashboard.html', context)
    else:
        try:
            employee = request.user.employee_profile
            salaries = employee.salaries.all().order_by('-salary_month')
        except Employee.DoesNotExist:
            employee = None
            salaries = []
        return render(request, 'employee_dashboard.html', {'employee': employee, 'salaries': salaries})


# --- Department ---
@admin_required
def dept_list(request):
    return render(request, 'department/list.html', {'departments': Department.objects.all()})


@admin_required
def dept_create(request):
    form = DepartmentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Department added.')
        return redirect('dept_list')
    return render(request, 'department/form.html', {'form': form, 'title': 'Add Department'})


@admin_required
def dept_edit(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    form = DepartmentForm(request.POST or None, instance=dept)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Department updated.')
        return redirect('dept_list')
    return render(request, 'department/form.html', {'form': form, 'title': 'Edit Department'})


@admin_required
def dept_delete(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        dept.delete()
        messages.success(request, 'Department deleted.')
        return redirect('dept_list')
    return render(request, 'confirm_delete.html', {'obj': dept, 'cancel_url': reverse('dept_list')})


# --- Designation ---
@admin_required
def desig_list(request):
    return render(request, 'designation/list.html', {'designations': Designation.objects.all()})


@admin_required
def desig_create(request):
    form = DesignationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Designation added.')
        return redirect('desig_list')
    return render(request, 'designation/form.html', {'form': form, 'title': 'Add Designation'})


@admin_required
def desig_edit(request, pk):
    desig = get_object_or_404(Designation, pk=pk)
    form = DesignationForm(request.POST or None, instance=desig)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Designation updated.')
        return redirect('desig_list')
    return render(request, 'designation/form.html', {'form': form, 'title': 'Edit Designation'})


@admin_required
def desig_delete(request, pk):
    desig = get_object_or_404(Designation, pk=pk)
    if request.method == 'POST':
        desig.delete()
        messages.success(request, 'Designation deleted.')
        return redirect('desig_list')
    return render(request, 'confirm_delete.html', {'obj': desig, 'cancel_url': reverse('desig_list')})


# --- Employee ---
@admin_required
def emp_list(request):
    employees = Employee.objects.select_related('department', 'designation').all()
    return render(request, 'employee/list.html', {'employees': employees})


@admin_required
def emp_create(request):
    form = EmployeeForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Employee added.')
        return redirect('emp_list')
    return render(request, 'employee/form.html', {'form': form, 'title': 'Add Employee'})


@admin_required
def emp_edit(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    form = EmployeeForm(request.POST or None, request.FILES or None, instance=emp)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Employee updated.')
        return redirect('emp_list')
    return render(request, 'employee/form.html', {'form': form, 'title': 'Edit Employee'})


@admin_required
def emp_delete(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        emp.delete()
        messages.success(request, 'Employee deleted.')
        return redirect('emp_list')
    return render(request, 'confirm_delete.html', {'obj': emp, 'cancel_url': reverse('emp_list')})


@login_required
def emp_detail(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    if not request.user.is_admin() and emp.user != request.user:
        messages.error(request, 'Access denied.')
        return redirect('dashboard')
    return render(request, 'employee/detail.html', {'emp': emp})


# --- Salary ---
@admin_required
def salary_list(request):
    f = SalaryFilter(request.GET, queryset=Salary.objects.select_related(
        'employee__department', 'employee__designation').all())
    return render(request, 'salary/list.html', {'filter': f})


@admin_required
def salary_create(request):
    form = SalaryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Salary record added.')
        return redirect('salary_list')
    return render(request, 'salary/form.html', {'form': form, 'title': 'Add Salary'})


@admin_required
def salary_edit(request, pk):
    sal = get_object_or_404(Salary, pk=pk)
    form = SalaryForm(request.POST or None, instance=sal)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Salary updated.')
        return redirect('salary_list')
    return render(request, 'salary/form.html', {'form': form, 'title': 'Edit Salary'})


@admin_required
def salary_delete(request, pk):
    sal = get_object_or_404(Salary, pk=pk)
    if request.method == 'POST':
        sal.delete()
        messages.success(request, 'Salary record deleted.')
        return redirect('salary_list')
    return render(request, 'confirm_delete.html', {'obj': sal, 'cancel_url': reverse('salary_list')})
