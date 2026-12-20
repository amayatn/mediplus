from django.urls import path
from . import views

urlpatterns = [
    path('',views.index, name="index"),
    path('blog-single',views.blog_single, name="blog-single"),
    path('contact',views.contact, name="contact"),
    path('doctor/',views.doctor, name="doctor"),
    path('services/',views.services, name="services"),
    path('appointment/',views.appointment, name="appointment"),
    path('portfolio-details/',views.portfolio_details, name="portfolio-details"),
    path('dashboard/',views.dashboard, name="dashboard"),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
]
