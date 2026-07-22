from django import forms
from .models import UserRegistrationModel


class UserRegistrationForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'pattern': '[a-zA-Z]+'}), required=True, max_length=100)
    loginid = forms.CharField(widget=forms.TextInput(attrs={'pattern': '[a-zA-Z]+'}), required=True, max_length=100)
    password = forms.CharField(widget=forms.PasswordInput(attrs={'pattern': '(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,}',
                                                                 'title': 'Must contain at least one number and one uppercase and lowercase letter, and at least 8 or more characters'}),
                               required=True, max_length=100)
    mobile = forms.CharField(widget=forms.TextInput(attrs={'pattern': '[56789][0-9]{9}'}), required=True,
                             max_length=100)
    email = forms.CharField(widget=forms.TextInput(attrs={'pattern': '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'}),
                            required=True, max_length=100)
    locality = forms.CharField(widget=forms.TextInput(), required=True, max_length=100)
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'cols': 22}), required=True, max_length=250)
    city = forms.CharField(widget=forms.TextInput(
        attrs={'autocomplete': 'off', 'pattern': '[A-Za-z ]+', 'title': 'Enter Characters Only '}), required=True,
        max_length=100)
    state = forms.CharField(widget=forms.TextInput(
        attrs={'autocomplete': 'off', 'pattern': '[A-Za-z ]+', 'title': 'Enter Characters Only '}), required=True,
        max_length=100)
    status = forms.CharField(widget=forms.HiddenInput(), initial='waiting', max_length=100)

    class Meta():
        model = UserRegistrationModel
        fields = '__all__'

from django import forms

class PredictionForm(forms.Form):
    HighBP = forms.FloatField(label='High Blood Pressure (0 or 1)', min_value=0, max_value=1)
    HighChol = forms.FloatField(label='High Cholesterol (0 or 1)', min_value=0, max_value=1)
    BMI = forms.FloatField(label='BMI', min_value=12, max_value=98)
    Smoker = forms.FloatField(label='Smoker (0 or 1)', min_value=0, max_value=1)
    Diabetes = forms.FloatField(label='Diabetes (0 or 1)', min_value=0, max_value=1)
    Age = forms.FloatField(label='Age', min_value=0)
    Sex = forms.FloatField(label='Sex (0 or 1)', min_value=0, max_value=1)
    PhysActivity = forms.FloatField(label='Physical Activity (0 or 1)', min_value=0, max_value=1)
    GenHlth = forms.FloatField(label='General Health (1-5)', min_value=1, max_value=5)
    Stroke = forms.FloatField(label='Stroke (0 or 1)', min_value=0, max_value=1)