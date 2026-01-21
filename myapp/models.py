from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    email = models.EmailField()
    service = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class client_form(models.Model):
    uname = models.CharField(max_length=100)
    uphone = models.CharField(max_length=10)
    uage = models.CharField(max_length=3)
    uemail = models.EmailField()
    uresume = models.FileField(upload_to='resumes/')
    ujob = models.CharField(max_length=100)

    def _str_(self):
        return self.uname