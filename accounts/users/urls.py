from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import (
    RegisterView,
    CustomTokenObtainPairView,  
    UserDetailView,
    LogoutView,

    ChangePasswordView,
    UserListView,
    UserDetailByIdView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("user/", UserDetailView.as_view(), name="user_detail"),    
    path("logout/", LogoutView.as_view(), name="logout"),
    path("change-password/", ChangePasswordView.as_view(), name="change_password"),
    path("users/", UserListView.as_view(), name="user_list"),
    path("users/<int:user_id>/", UserDetailByIdView.as_view(), name="user_detail_by_id"),
]


