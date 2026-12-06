from django.urls import path

from . import views

app_name = 'users'

urlpatterns = [
    path('registration/', views.register, name='registration'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
]
