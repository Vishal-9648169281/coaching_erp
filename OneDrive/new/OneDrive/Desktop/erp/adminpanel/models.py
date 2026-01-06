from django.db import models


# ================= COACHING SCHEDULE =================
class CoachingSchedule(models.Model):
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return f"{self.date} - {self.time}"


# ================= NEW: TIMETABLE =================
class TimeTable(models.Model):
    DAYS = [
        ('MON', 'Monday'),
        ('TUE', 'Tuesday'),
        ('WED', 'Wednesday'),
        ('THU', 'Thursday'),
        ('FRI', 'Friday'),
        ('SAT', 'Saturday'),
    ]

    day = models.CharField(max_length=3, choices=DAYS)
    subject = models.CharField(max_length=100)
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        ordering = ['day', 'start_time']

    def __str__(self):
        return f"{self.get_day_display()} - {self.subject}"
