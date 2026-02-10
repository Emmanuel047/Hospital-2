from django.contrib.auth.views import LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name = 'register'),
    path('login/', views.CustomLoginView.as_view(), name = 'login'),
    path('logout/', views.LogoutView.as_view(), name = 'logout'),
    path('home/', views.HomeView.as_view(), name = 'home'),
    path('patient/', views.patient_profile, name = 'patient_profile'),
]
