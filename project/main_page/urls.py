"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from .views import home, loginForm, registrationForm, main_p, email, code, password

urlpatterns = [
    path('', home, name='home'),
    path('login/', loginForm, name='login'),
    path('registration/', registrationForm, name='registration'),
    path('main', main_p, name='main_page'),
    path('email', email, name='email'),
    path('code/<str:code_type>', code, name='code'),
    path('password', password, name='password')
]
