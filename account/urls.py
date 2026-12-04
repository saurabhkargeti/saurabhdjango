from  django.urls import path
from .import views

urlpatterns=[
    path('signin.html', views.signin, name='signin'),
    path('register.html', views.register, name='register'),
    path('logout/', views.logout, name='logout'),
]