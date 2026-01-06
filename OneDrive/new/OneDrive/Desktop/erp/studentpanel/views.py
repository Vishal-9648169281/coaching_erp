from datetime import date
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from adminpanel.models import CoachingSchedule, TimeTable
from .models import StudentRequest


# ================= STUDENT DASHBOARD =================
@login_required
def student_dashboard(request):
    today = date.today()

    # Show today and upcoming coaching schedules
    schedules = CoachingSchedule.objects.filter(
        date__gte=today
    ).order_by('date')

    # Fetch student's latest request (if any)
    my_request = StudentRequest.objects.filter(
        student=request.user
    ).order_by('-created_at').first()

    return render(request, 'studentpanel/dashboard.html', {
        'schedules': schedules,
        'my_request': my_request
    })


# ================= ACCEPT REQUEST =================
@login_required
def accept_timing(request, schedule_id):
    StudentRequest.objects.create(
        student=request.user,
        schedule_id=schedule_id,
        request_type='ACCEPT'
    )
    return redirect('student-dashboard')


# ================= CHANGE REQUEST =================
@login_required
def request_change(request, schedule_id):
    if request.method == 'POST':
        reason = request.POST.get('reason', '')

        StudentRequest.objects.create(
            student=request.user,
            schedule_id=schedule_id,
            request_type='CHANGE',
            reason=reason
        )
        return redirect('student-dashboard')

    return render(request, 'studentpanel/request_change.html')


# ================= LEAVE REQUEST =================
@login_required
def request_leave(request, schedule_id):
    StudentRequest.objects.create(
        student=request.user,
        schedule_id=schedule_id,
        request_type='LEAVE'
    )
    return redirect('student-dashboard')


# ================= MY REQUESTS (HISTORY) =================
@login_required
def my_requests(request):
    requests = StudentRequest.objects.filter(
        student=request.user
    ).order_by('-created_at')

    return render(request, 'studentpanel/my_requests.html', {
        'requests': requests
    })


# ================= STUDENT TIMETABLE (NEW) =================
@login_required
def student_timetable(request):
    timetable = TimeTable.objects.all().order_by('day', 'start_time')

    return render(request, 'studentpanel/timetable.html', {
        'timetable': timetable
    })
