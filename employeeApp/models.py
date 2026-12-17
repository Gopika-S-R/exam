from django.db import models

# Create your models here.

class LeaveRequest(models.Model):
    LEAVE_CHOICES=[
        ('casual','casual'),
        ('sick','sick'),
        ('annual','annual'),
        ('emergency','emergency')
    ]
    STATUS_CHOICES=[
        ('pending','pending'),
        ('approved','approved'),
        ('rejected','rejected')
    ]
    employeee_name=models.CharField(max_length=100,null=False)
    leave_type=models.CharField(max_length=100,choices=LEAVE_CHOICES)
    reason=models.TextField(max_length=200,null=False)
    start_date=models.DateField()
    end_date=models.DateField()
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default='pending')

