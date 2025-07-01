from django.db import models
from django.utils import timezone
from ckeditor.fields import RichTextField




# Create your models here.
STARS_COUNT = [
    (1, 'one'),
    (2, 'two'),
    (3, 'three'),
    (4, 'four'),
    (5, 'five'),
    
]


class GenaralInfo(models.Model):
    company_name = models.CharField(max_length=100, default='company')
    location = models.CharField(max_length=150,)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    open_hours = models.CharField(max_length=100, null=True, blank=True)
    video_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    facebook_url = models.URLField(blank=True, null=True)
    instagram_url =  models.URLField(blank=True, null=True)
    
    
    def __str__(self):
        return self.company_name    




class Services(models.Model):
    icon = models.CharField(max_length=50, blank=True, null=True)
    title = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    
    def __str__(self):
        return self.title    
    
    

class Testimonial(models.Model):
    user_image = models.CharField(max_length=255, blank=True, null=True)
    rating_count = models.IntegerField(choices=STARS_COUNT )
    username = models.CharField(max_length=50)
    user_job_title = models.CharField(max_length=50)
    review = models.TextField()
    
    
    def __str__(self):
        return f'{self.username} - {self.user_job_title}'
    
    

class FAQ(models.Model):
    question = models.CharField(max_length=300)
    answer = models.TextField()
    
    def __str__(self):
        return self.question
    
    

class ContactFormLog(models.Model):
    name = models.CharField(max_length=100) 
    email = models.EmailField()   
    subject = models.CharField(max_length=200)
    message = models.TextField()
    action_time = models.DateTimeField(null=True, blank=True)
    is_success = models.BooleanField(default=False)
    is_error = models.BooleanField(default=False)
    error_message = models.TextField(null=True, blank=True)
    
    def __str__(self):
        return self.email
    


class Author(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    joined_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return self.first_name
    
    
    
    
class Blog(models.Model):
    blog_image = models.CharField(max_length=250, null=True, blank=True)
    categories = models.CharField(max_length=100, null=True, blank=True)
    title = models.CharField(max_length=250)
    author = models.ForeignKey(Author,on_delete=models.PROTECT, null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    content = RichTextField()
    
    def __str__(self):
        return self.title
    
    