from django import forms
from .models import CoachingSchedule, TimeTable


# ================= COACHING SCHEDULE FORM =================
class CoachingScheduleForm(forms.ModelForm):
    class Meta:
        model = CoachingSchedule
        fields = ['date', 'time']
        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
        }


# ================= NEW: TIMETABLE FORM =================
class TimeTableForm(forms.ModelForm):
    class Meta:
        model = TimeTable
        fields = ['day', 'subject', 'start_time', 'end_time']
        widgets = {
            'day': forms.Select(attrs={'class': 'form-control'}),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject name'
            }),
            'start_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'end_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
        }
