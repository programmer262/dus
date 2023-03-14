from django.db import models
from django.conf import settings
# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    picture = models.ImageField(upload_to="Profile-pics/")
    date_of_birth = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.user.username   