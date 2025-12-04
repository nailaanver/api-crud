from django.urls import path
from .views import get_user,create_user,user_detail,search_users
urlpatterns = [
    path('users/',get_user,name='get_user'),
    path('users/create/',create_user,name='create_user'),
    path('users/<int:pk>',user_detail,name='user_dtail'),
    path('users/search/', search_users, name='search_users'),

]