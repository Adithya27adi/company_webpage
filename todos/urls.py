from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='home'),
    path('contact/',views.contact,name='contact'),
    path('blog_detail/<int:pk>/',views.blog_detail,name='blog_detail'),
    path('blogs/',views.blogs,name='blogs'),
   
]
