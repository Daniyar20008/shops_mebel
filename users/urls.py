from django.urls import path
from users.views import profile, logout, registration, login


app_name = 'users'

urlpatterns = [
    path('profile/', profile, name='profile'),
    path('logout/', logout, name='logout'),
    path('registration/', registration, name='registration'),
    path('login/', login, name='login')
]


















