from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    category_name=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.category_name
    
   
status_choices=[
    ('draft','Draft'),
    ('puplished','Puplished')
]



   
class Artical(models.Model):
    title=models.CharField(max_length=100)
    slug=models.SlugField(max_length=1000)
    shot_description=models.TextField(max_length=1000)
    detail_description=models.TextField(max_length=1000)
    author=models.ForeignKey(to=User,on_delete=models.CASCADE)
    Category=models.ForeignKey(to=Category,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    image=models.ImageField(upload_to='Final_Project/media')
    status=models.CharField(choices=status_choices,max_length=10)
    is_treanding=models.BooleanField(default=False)
    