from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('contact/', views.contact_form, name='contact_form'),
    path('blog-detail/<blog_id>',views.blog_detail, name='blog_detail'),
    path('blogs/',views.blogs, name='blogs'),
    
]
