from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Student
from django.db.models import Q

def home(request):
    return redirect('login')
# Register View
def register_view(request):

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password != confirm:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        User.objects.create_user(
            username=username,
            password=password
        )

        messages.success(request, "Registration successful")
        return redirect('login')

    return render(request, 'registration/register.html') 

# Login View
def login_view(request):

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('student_list')

        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'registration/login.html')

#logout view
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def student_list(request):

    search = request.GET.get('search')

    if search:
        students = Student.objects.filter(
            Q(full_name__icontains=search) |
            Q(course__icontains=search)
        )
    else:
        students = Student.objects.all()

    return render(request, 'students/student_list.html', {'students': students})

#Student List (READ)
@login_required(login_url='login')
def student_list(request):

    search = request.GET.get('search')

    if search:
        students = Student.objects.filter(full_name__icontains=search)
    else:
        students = Student.objects.all()

    return render(request, 'students/student_list.html', {'students': students})

# Add Student (CREATE)
@login_required(login_url='login')
def add_student(request):

    if request.method == "POST":

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        course = request.POST.get('course')
        admission = request.POST.get('admission')

        Student.objects.create(
            full_name=name,
            email=email,
            phone=phone,
            course=course,
            date_of_admission=admission
        )

        messages.success(request, "Student added successfully")

        return redirect('student_list')

    return render(request, 'students/student_form.html')

# Edit Student (UPDATE)
@login_required(login_url='login')
def edit_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":

        student.full_name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.course = request.POST.get('course')
        student.date_of_admission = request.POST.get('admission')

        student.save()

        messages.success(request, "Student updated successfully")

        return redirect('student_list')

    return render(request, 'students/student_form.html', {'student': student})

#Delete student
@login_required(login_url='login')
def delete_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully")
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {'student': student})

