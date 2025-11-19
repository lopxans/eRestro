from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', log_out, name='logout'),
    path('password-change/', CustomPasswordChangeView.as_view(), name='password_change'),
    
    # forget passwrod
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='accounts/forget/password_reset.html'), name="password_reset"),
    path('password_reset_done/', auth_views.PasswordResetDoneView.as_view(template_name='accounts/forget//password_reset_done.html'), name="password_reset_done"),
    path('password_reset_confirm/<uidb64>/<token>', auth_views.PasswordResetConfirmView.as_view(template_name='accounts/forget//password_reset_confirm.html'), name="password_reset_confirm"),
    path('password_reset_complete/', auth_views.PasswordResetCompleteView.as_view(template_name='accounts/forget/password_reset_complete.html'), name="password_reset_complete"),
    # end forget passwordz
    
    path('profile/', profile, name="profile"),
    path('profile/edit/', profile_edit, name="profile_edit"),
    
    
    # user list
    path('manage-users/', manage_users, name='manage_users'),
    path('update-user/<int:user_id>/', update_user, name='update_user'),
]
