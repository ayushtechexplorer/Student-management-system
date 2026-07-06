from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Student
from .forms import StudentForm, StudentUserCreationForm, LoginForm


# ----------------------------
# Home Page
# ----------------------------
def home(request):
    return render(request, 'core/home.html')


# ----------------------------
# Register User
# ----------------------------
def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = StudentUserCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Registration successful! Please login."
            )

            return redirect('login')

    else:
        form = StudentUserCreationForm()

    return render(request, 'core/register.html', {
        'form': form
    })


# ----------------------------
# Login
# ----------------------------
def user_login(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = LoginForm(request.POST)

        if form.is_valid():

            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)

                messages.success(request, "Login successful!")

                return redirect('dashboard')

            else:
                messages.error(
                    request,
                    "Invalid username or password."
                )

    else:
        form = LoginForm()

    return render(request, 'core/login.html', {
        'form': form
    })


# ----------------------------
# Logout
# ----------------------------
@login_required
def user_logout(request):

    logout(request)

    messages.success(
        request,
        "Logged out successfully."
    )

    return redirect('login')


# ----------------------------
# Dashboard
# ----------------------------
@login_required
def dashboard(request):

    total_students = Student.objects.count()

    context = {
        'total_students': total_students,
    }

    return render(
        request,
        'core/dashboard.html',
        context
    )


# ----------------------------
# Student List
# ----------------------------
@login_required
def student_list(request):

    students = Student.objects.all().order_by('-created_at')

    return render(
        request,
        'core/student_list.html',
        {
            'students': students
        }
    )


# ----------------------------
# Add Student
# ----------------------------
@login_required
def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            student = form.save(commit=False)

            student.user = request.user

            student.save()

            messages.success(
                request,
                "Student added successfully!"
            )

            return redirect('student_list')

    else:

        form = StudentForm()

    return render(
        request,
        'core/add_student.html',
        {
            'form': form
        }
    )


# ----------------------------
# View Student
# ----------------------------
@login_required
def view_student(request, student_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    return render(
        request,
        'core/view_student.html',
        {
            'student': student
        }
    )


# ----------------------------
# Edit Student
# ----------------------------
@login_required
def edit_student(request, student_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    if request.method == "POST":

        form = StudentForm(
            request.POST,
            instance=student
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Student updated successfully!"
            )

            return redirect('student_list')

    else:

        form = StudentForm(instance=student)

    return render(
        request,
        'core/edit_student.html',
        {
            'form': form,
            'student': student
        }
    )


# ----------------------------
# Delete Student
# ----------------------------
@login_required
def delete_student(request, student_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    if request.method == "POST":

        student.delete()

        messages.success(
            request,
            "Student deleted successfully!"
        )

        return redirect('student_list')

    return render(
        request,
        'core/delete_student.html',
        {
            'student': student
        }
    )