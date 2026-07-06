from django.urls import path
from . import views

urlpatterns = [

    # ----------------------------
    # Home
    # ----------------------------
    path('', views.home, name='home'),

    # ----------------------------
    # Authentication
    # ----------------------------
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # ----------------------------
    # Dashboard
    # ----------------------------
    path('dashboard/', views.dashboard, name='dashboard'),

    # ----------------------------
    # Student Management
    # ----------------------------
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/view/<int:student_id>/', views.view_student, name='view_student'),
    path('students/edit/<int:student_id>/', views.edit_student, name='edit_student'),
    path('students/delete/<int:student_id>/', views.delete_student, name='delete_student'),

]