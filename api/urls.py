from django.urls import path
from .views import health_check, login_view, logout_view, search_recipes_view

urlpatterns = [
    path('health/', health_check, name='health_check'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('search/', search_recipes_view, name='search'),
]
