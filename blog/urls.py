from django.urls import path
from .views import home , about
from django.contrib.auth.views import LogoutView , LoginView


urlpatterns = [
    path('', home,name='home'),
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('about/', about, name='about'),
]