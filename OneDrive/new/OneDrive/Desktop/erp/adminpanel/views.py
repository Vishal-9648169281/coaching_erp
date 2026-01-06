from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test

from .forms import CoachingScheduleForm, TimeTableForm
from .models import CoachingSchedule, TimeTable
from studentpanel.models import StudentRequest


# ================= ADMIN CHECK =================
def is_admin(user):
    return user.is_staff


# ================= ADMIN DASHBOARD =================
@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    # Add coaching schedule
    if request.method == 'POST':
        form = CoachingScheduleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin-dashboard')
    else:
        form = CoachingScheduleForm()

    schedules = CoachingSchedule.objects.all().order_by('-date')
    requests = StudentRequest.objects.all().order_by('-created_at')

    return render(request, 'adminpanel/dashboard.html', {
        'form': form,
        'schedules': schedules,
        'requests': requests
    })


# ================= UPDATE STUDENT REQUEST STATUS =================
@login_required
@user_passes_test(is_admin)
def update_request_status(request, request_id, status):
    req = get_object_or_404(StudentRequest, id=request_id)
    req.status = status
    req.save()
    return redirect('admin-dashboard')


# ================= TIMETABLE MANAGEMENT =================
@login_required
@user_passes_test(is_admin)
def timetable_manage(request):
    if request.method == 'POST':
        form = TimeTableForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('timetable-manage')
    else:
        form = TimeTableForm()

    timetable = TimeTable.objects.all().order_by('day', 'start_time')

    return render(request, 'adminpanel/timetable.html', {
        'form': form,
        'timetable': timetable
    })
