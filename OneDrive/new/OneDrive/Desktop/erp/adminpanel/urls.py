from django.urls import path
from .views import (
    admin_dashboard,
    update_request_status,
    timetable_manage
)

urlpatterns = [
    # Admin Dashboard
    path('dashboard/', admin_dashboard, name='admin-dashboard'),

    # Approve / Reject Student Requests
    path(
        'request/<int:request_id>/<str:status>/',
        update_request_status,
        name='update-request'
    ),

    # Timetable Management
    path('timetable/', timetable_manage, name='timetable-manage'),
]

