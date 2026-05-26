from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here


# Extindem utilizatorul standard pentru confirmare (UC1)
class User(AbstractUser):
    is_confirmed = models.BooleanField(default=False)
    is_community_admin = models.BooleanField(default=False)

# Modelul pentru resurse (UC4)
class Resource(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='resources/')
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    is_active = models.BooleanField(default=True)

# Modelul pentru împrumuturi (UC5)
class Loan(models.Model):
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE)
    requester = models.ForeignKey(User, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    message = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, default='PENDING')

from django.core.validators import MinValueValidator, MaxValueValidator

class Review(models.Model):
    loan = models.OneToOneField(Loan, on_delete=models.CASCADE, related_name='review')
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)