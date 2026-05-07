from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('departments/', views.dept_list, name='dept_list'),
    path('departments/add/', views.dept_create, name='dept_create'),
    path('departments/<int:pk>/edit/', views.dept_edit, name='dept_edit'),
    path('departments/<int:pk>/delete/', views.dept_delete, name='dept_delete'),

    path('designations/', views.desig_list, name='desig_list'),
    path('designations/add/', views.desig_create, name='desig_create'),
    path('designations/<int:pk>/edit/', views.desig_edit, name='desig_edit'),
    path('designations/<int:pk>/delete/', views.desig_delete, name='desig_delete'),

    path('employees/', views.emp_list, name='emp_list'),
    path('employees/add/', views.emp_create, name='emp_create'),
    path('employees/<int:pk>/', views.emp_detail, name='emp_detail'),
    path('employees/<int:pk>/edit/', views.emp_edit, name='emp_edit'),
    path('employees/<int:pk>/delete/', views.emp_delete, name='emp_delete'),

    path('salaries/', views.salary_list, name='salary_list'),
    path('salaries/add/', views.salary_create, name='salary_create'),
    path('salaries/<int:pk>/edit/', views.salary_edit, name='salary_edit'),
    path('salaries/<int:pk>/delete/', views.salary_delete, name='salary_delete'),
]
