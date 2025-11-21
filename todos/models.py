from django.db import models
from django.utils import timezone
from ckeditor.fields import RichTextField

# Create your models here.
class GeneralInfo(models.Model):
    company_name=models.CharField(max_length=255,default="Company")
    location=models.CharField(max_length=255)
    email=models.EmailField(max_length=255)
    open_hours=models.CharField(max_length=100,blank=True,null=True)
    video_url=models.URLField(blank=True,null=True)
    twitter_url=models.URLField(blank=True,null=True)
    facebook_url=models.URLField(blank=True,null=True)
    instagram_url=models.URLField(blank=True,null=True)
    linkdin_url=models.URLField(blank=True,null=True)
    phone=models.CharField(max_length=20,blank=True,null=True)


    def __str__(self):
        return self.company_name
    
class Services(models.Model):
    title=models.CharField(max_length=255)
    discription=models.TextField()
    icon=models.CharField(max_length=100)

    def __str(self):
        return self.title
    
class Testimonials(models.Model):
    image=models.CharField(max_length=255)
    count=[
        (1,"one"),
        (2,"two"),
        (3,"three"),
        (4,"four"),
        (5,"five"),
    ]
    rating=models.IntegerField(choices=count,default=5)
    name=models.CharField(max_length=100)
    job=models.CharField(max_length=100)
    review=models.TextField()

    def __str__(self):
        return f"{self.name} - {self.job}"

class Freq(models.Model):
    question=models.CharField(max_length=255)
    answer=models.TextField()

    def __str__(self):
        return self.question
    
class Contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    subject=models.CharField(max_length=255)
    message=models.TextField()
    action=models.DateTimeField(blank=True,null=True)
    error_message=models.TextField(blank=True,null=True)
    is_success=models.BooleanField(default=False)
    is_error=models.BooleanField(default=False)


    def __str__(self):
        return f"{self.name} - {self.email}"
    
class Author(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    country=models.CharField(max_length=100)
    joined_at=models.DateTimeField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Blog(models.Model):
    blog_image=models.CharField(max_length=255,blank=True,null=True)
    category=models.CharField(max_length=50,blank=True,null=True)
    title=models.CharField(max_length=200)
    # author=models.CharField(max_length=100)
    author=models.ForeignKey(Author,on_delete=models.PROTECT,blank=True,null=True)
    created_at=models.DateTimeField(default=timezone.now())
    content=RichTextField(blank=True,null=True)

    def __str__(self):
        return self.title




