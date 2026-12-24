from django.urls import path
from . import views
from django.urls import path
from .views import student_list, approve_student

urlpatterns = [
    path('',views.home,name='home'),
    path('login/',views.login,name='login'),
    path('registration/',views.registration,name='registration'),
    path('send_otp/',views.send_otp,name='send_otp'),
    # path('otp_sent/',views.otp_sent,name='otp_sent'),
    # path('otp/',views.otp,name='otp'),
    path('success/',views.success,name='success'),
    path('verify_otp/',views.verify_otp,name='verify_otp'),
    path('complaint/',views.student,name='complaint'),
    path('student_complaints/',views.student_complaints,name='student_complaints'),
    path('student_dashboard/',views.student_dashboard,name='student_dashboard'),
    path('Approve/',views.Approve,name='Approve'),

    



    path('students/',views.student_list, name='student_list'),
    path('student/<int:student_id>/',views.approve_student, name='approve_student'),   

    path('user_adding/',views.add_user,name='user_adding'),
    path('complaint_raise/',views.complaint_raise,name='complaint_raise'),
    path('complaints/',views.complaints,name='complaints'),
    
]


