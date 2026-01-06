from django.urls import path
from .views import (
    student_dashboard,
    accept_timing,
    request_change,
    request_leave,
    my_requests,
    student_timetable
)

urlpatterns = [
    # Student Dashboard
    path('dashboard/', student_dashboard, name='student-dashboard'),

    # Student Requests
    path('accept/<int:schedule_id>/', accept_timing, name='accept'),
    path('change/<int:schedule_id>/', request_change, name='change'),
    path('leave/<int:schedule_id>/', request_leave, name='leave'),

    # Request History
    path('my-requests/', my_requests, name='my-requests'),

    # Timetable (NEW)
    path('timetable/', student_timetable, name='student-timetable'),
]
