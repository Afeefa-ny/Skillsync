from django.urls import path
from . import views


urlpatterns = [
    # path('', views.home, name='home'),  # Home page
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('skills/', views.skills, name='skills'),
    path('courses/', views.courses, name='courses'),
    path('jobs/', views.jobs, name='jobs'),
    path('profile_form/', views.profile_form, name='profile_form'),
path('success/<int:pk>/', views.success, name='success'),
path('send_request/<int:pk>/', views.send_request, name='send_request'),
# path('profile/', views.profile_view, name='profile'),
        path('h', views.h, name='h'),

]
