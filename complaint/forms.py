from django import forms
from .models import Student
from .models import Complaint


class OTPForm(forms.Form):
    email = forms.EmailField(label='Email')

class StudentRegistrationForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'department', 'student_id']

# class student_complaintsForm(forms.ModelForm):
#     class Meta:
#         model = Student
#         fields = ['department','year',]


from django import forms
from .models import User

class UserForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = User
        fields = ['name', 'email', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match")
     
class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['student_id', 'student_name', 'department', 'year', 'complaint']
