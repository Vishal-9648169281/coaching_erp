from django.db import models
from adminpanel.models import CoachingSchedule
from django.contrib.auth.models import User

class StudentRequest(models.Model):
    REQUEST_CHOICES = [
        ('ACCEPT', 'Accept'),
        ('CHANGE', 'Request Time Change'),
        ('LEAVE', 'Request Leave'),
    ]

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    schedule = models.ForeignKey(CoachingSchedule, on_delete=models.CASCADE)
    request_type = models.CharField(max_length=10, choices=REQUEST_CHOICES)
    reason = models.TextField(blank=True)

    # 🔴 NEW FIELD (IMPORTANT)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.request_type} - {self.status}"
