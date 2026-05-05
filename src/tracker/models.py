from datetime import date

from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # Add other fields for the User model
    date_of_birth = models.DateField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    
    

class Habit(models.Model):#tracks habits
    habit_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()    
    goal = models.CharField(max_length=255)
    start_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

class HabitLog(models.Model): #tracks actions
    log_id = models.AutoField(primary_key=True)
    habit_id = models.ForeignKey(Habit, on_delete=models.CASCADE)
    date = models.DateField()
    completed = models.BooleanField(default=False)

class DailyJournal(models.Model): #tracks thoughts/reflection
   user = models.ForeignKey(Profile, on_delete=models.CASCADE)
   date = models.DateField()
   success_description = models.TextField(desc="Describe any successes or achievements you had today related to your habits.")
   pitfalls_description = models.TextField(desc="Describe any challenges or obstacles you faced today that hindered your progress.")
   improvement_description = models.TextField(desc="Describe any areas where you think you can improve or do better.")
   habitfriction = models.CharField(max_length=255, desc="Describe any friction points you encountered while trying to maintain your habits.")
   mood = models.CharField(max_length=255, desc="Describe your overall mood and feelings for the day.")
   created_at = models.DateTimeField(auto_now_add=True)
   updated_at = models.DateTimeField(auto_now=True)
