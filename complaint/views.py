from django.shortcuts import render,redirect
from django.template import loader
from django.http import HttpResponse
from django.core.mail import send_mail
from .forms import *
from .utils import *
from django.conf import settings
from .forms import OTPForm  # Import your OTPForm class
import random
from django.shortcuts import redirect, get_object_or_404
from .models import Student
from .models import Member
from django.contrib.auth.hashers import make_password
from .forms import UserForm




# Create your views here.
def home(request):
    template = loader.get_template('components/home.html')
    return HttpResponse(template.render())

def login(request):
  return render(request,'pages/admin.html')

    
# def registration(request):
#     if request.method == 'POST':
#         form = StudentRegistrationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             # return redirect('otp_sent')  # Redirect to a success page after registration
#     else:
#         form = StudentRegistrationForm()
#     return render(request, 'pages/registration.html', {'form': form})



def registration(request):
    if request.method == 'POST':
        # Process the form data
        name = request.POST.get('name')
        print(name,"name")
        student_id = request.POST.get('student_id')
        department = request.POST.get('department')
        email = request.POST.get('email')
        password = request.POST.get('password')
        conform_password = request.POST.get('conform_password')

        # Check if passwords match
        if password != conform_password:
            return HttpResponse('Passwords do not match')
        
        else:
            # Hash the password
            hashed_password = make_password(password)

            # Create Student object and save to the database
            student = Student(name=name, student_id=student_id, department=department, email=email, password=hashed_password)
            student.save()
            return redirect('send_otp')


        
        # Redirect to a success page or do any other action here
       

    return render(request, 'pages/registration.html')

  

def otp_sent(request):
  return render(request,'pages/otp_sent.html')


# def otp(request):
    # return render(request,'pages/otp.html')
   

def success(request):
    template = loader.get_template('pages/success.html')
    return HttpResponse(template.render())


# views.py

def generate_otp(length=6):
    """
    Generate a random OTP of given length.
    """
    return ''.join(random.choices('0123456789', k=length))

def send_otp(request):
    if request.method == 'POST':
        form = OTPForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            otp = generate_otp()
            request.session['otp'] = otp  # Store OTP in session for verification
            send_mail(
                'Your OTP',
                f'Your OTP is: {otp}',
                settings.EMAIL_HOST_USER,  # Sender's email address
                [email],
                fail_silently=False,
            )
            return redirect('verify_otp')  # Redirect to OTP verification page
    else:
        form = OTPForm()
    return render(request, 'pages/send_otp.html', {'form': form})


def verify_otp(request):
    if request.method == 'POST':
        # Retrieve the OTP entered by the user
        digit1 = request.POST.get('digit1')
        digit2 = request.POST.get('digit2')
        digit3 = request.POST.get('digit3')
        digit4 = request.POST.get('digit4')
        digit5 = request.POST.get('digit5')
        digit6 = request.POST.get('digit6')
        
        # Concatenate the digits to form the entered OTP
        otp_entered = digit1 + digit2 + digit3 + digit4 + digit5 + digit6
        
        # Retrieve the OTP stored in the session
        otp_stored = request.session.get('otp')

        # Compare the entered OTP with the stored OTP
        if otp_entered == otp_stored:
            # Correct OTP entered
            # You can perform additional actions here, such as logging the user in, etc.
            return redirect('success')  # Redirect to a success page
        else:
            # Incorrect OTP entered
            error = 'Invalid OTP. Please try again.'
            return render(request, 'pages/otp.html', {'error': error})
    else:
        return render(request, 'pages/otp.html')

def student(request):
  return render(request,'student.html')

def student_complaints(request):
#   if request.method == 'POST':
#        department = request.POST.get('department')
#        year = request.POST.get('year')
#        student = Student( department=department, year=year,)
#        student.save()
  return render(request,'pages/student complaints.html')
   

def student_dashboard(request):
  return render(request,'pages/student_dashboard.html')


# student approvels views

def Approve(request):
    registration = registration.objects.all()
    for registration in registrations:
        registration_id = registration.id
        print(registration_id)
    re = registration.objects.get(id=registration_id)
    re.status = 1  
    re.save()
    subject = 'Registration has been approved..'
    message = 'Your registration has been approved. You may now proceed.'
    from_email = 'snehachindadhi@gmail.com'  
    to_email = re.email  
    send_mail(subject, message, from_email, [to_email])
    registrations =registration.objects.filter(status=0)
    return HttpResponse("Register found and approved.".format(re.id))



def approve_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'approve':
            # Perform approve action
            pass
        elif action == 'reject':
            # Perform reject action
            pass
    return redirect('student_list.html')



def student_list(request):
    students = Student.objects.all()
    print(students,"student")
    return render(request, 'pages/student_list.html', {'students': students})


# from django.shortcuts import render, redirect
# from .forms import StudentRegistrationForm
# from .models import Student  # Assuming you have a Student model

# def register_student(request):
#     if request.method == 'POST':
#         form = StudentRegistrationForm(request.POST)
#         if form.is_valid():
#             # Save student data to the database
#             Student.objects.create(
#                 name=form.cleaned_data['name'],
#                 email=form.cleaned_data['email'],
#                 department=form.cleaned_data['department'],
#                 student_id=form.cleaned_data['student_id']
#             )
#             return redirect('student_list')  # Redirect to student list page
#     else:
#         form = StudentRegistrationForm()
#     return render(request, 'pages/registration.html', {'form': form})


# def student_list(request):
#     students = Student.objects.all()
#     print(student,"student")
#     return render(request, 'pages/student_list.html', {'students': students})


def add_user(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = UserForm()
    
    return render(request, 'pages/user_adding.html', {'form': form})

def success(request):
    return render(request, 'success.html')

from django.shortcuts import render, redirect
from .forms import ComplaintForm
from .models import Complaint

def complaint_raise(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('')
    else:
        form = ComplaintForm()
    return render(request, 'pages/complaint_raise.html', {'form': form})

def student_list(request):
    complaints = Complaint.objects.all()
    return render(request, 'pages/student_list.html', {'complaints': complaints})

def mark_as_solved(request, complaint_id):
    if request.method == 'POST':
        complaint = Complaint.objects.get(id=complaint_id)
        complaint.delete()  # Assuming solved complaints are deleted. Modify if different behavior is needed.
        return redirect('student_list')

  
def complaints(request):
    students = Student.objects.all()
    print(student,"student")
    return render(request, 'pages/complaints.html', {'students': students})