from django.db import models



class Notification(models.Model):

    CHANNEL_CHOICES = (
        ('email', 'Email'),
        ('phone', 'Phone'),
    )

    user = models.CharField(max_length=100)
    email = models.EmailField()
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    channel = models.CharField(max_length=200,choices=CHANNEL_CHOICES,default='email')
