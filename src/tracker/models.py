from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    date_of_birth = models.DateField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to="profile_pics/", null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    bio = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.user.username


class Habit(models.Model):
    user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    goal = models.CharField(max_length=255)
    start_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class HabitLog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE)
    date = models.DateField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.habit.title} - {self.date} - {self.completed}"


class DailyJournal(models.Model):
    user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    date = models.DateField()
    success_description = models.TextField(help_text="Describe any successes or achievements you had today related to your habits.")
    pitfalls_description = models.TextField(help_text="Describe any challenges or obstacles you faced today that hindered your progress.")
    improvement_description = models.TextField(help_text="Describe any areas where you think you can improve or do better.")
    habit_friction = models.CharField(max_length=255, help_text="Describe any friction points you encountered while trying to maintain your habits.")
    mood = models.CharField(max_length=255, help_text="Describe your overall mood and feelings for the day.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Journal for {self.user.user.username} on {self.date}"