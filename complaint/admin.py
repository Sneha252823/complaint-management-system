from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Member,Student


class MemberAdmin(admin.ModelAdmin):
    list_display = ('username', 'password', 'conformpassword', 'email')

admin.site.register(Member, MemberAdmin)



class StudentDetails(admin.ModelAdmin):
    list_display = ('name','email','department','student_id','password')
admin.site.register(Student,StudentDetails)

# class student_complaints(admin.ModelAdmin):
#     list_display = ('department','year')
# admin.site.register(Student,student_complaints)    

from django.contrib import admin
from .models import User

class UserAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')
    search_fields = ('name', 'email')

admin.site.register(User, UserAdmin)


from django.contrib import admin
from .models import Complaint

class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'student_name', 'department', 'year', 'complaint')
    search_fields = ('student_id', 'student_name', 'department', 'year', 'complaint')
    list_filter = ('department', 'year')

admin.site.register(Complaint, ComplaintAdmin)
