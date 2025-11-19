from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView
from django.views.generic import CreateView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from .forms import RegisterForm, LoginForm, CustomPasswordChangeForm
from django.contrib.auth import logout
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm, UserUpdateForm


# User Registration View
class RegisterView(SuccessMessageMixin, CreateView):
    form_class = RegisterForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('login')
    success_message = "Account created successfully! Please login."

    def form_invalid(self, form):
        """Add error message on form invalid"""
        messages.error(self.request, "Registration failed. Please correct the errors below.")
        return super().form_invalid(form)

# User Login View
class CustomLoginView(LoginView):
    form_class = LoginForm
    template_name = 'accounts/login.html'
    redirect_authenticated_user = False

    def form_invalid(self, form):
        messages.error(self.request, "Invalid username or password.")
        return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy('home')

# User Logout View

def log_out(request):
    logout(request)
    return redirect('login')

# Password Change View
class CustomPasswordChangeView(SuccessMessageMixin, PasswordChangeView):
    form_class = CustomPasswordChangeForm
    template_name = 'accounts/password_change.html'
    success_url = reverse_lazy('login')  # Redirect to login after password change
    success_message = "Password changed successfully! Please login with new password."

    def form_invalid(self, form):
        messages.error(self.request, "Password change failed. Please correct the errors below.")
        return super().form_invalid(form)
    


@login_required
def profile(request):
    return render(request, 'accounts/profile.html')


@login_required
def profile_edit(request):
    profile = request.user.profile

    if request.method == "POST":
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()

            messages.success(request, "Profile successfully updated!")
            return redirect("profile")

    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileForm(instance=profile)

    return render(
        request,
        'accounts/profile_edit.html',
        {
            'user_form': user_form,
            'profile_form': profile_form
        }
    )


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User

# Check if superuser
def superuser_required(user):
    return user.is_superuser

@login_required
@user_passes_test(superuser_required)
def manage_users(request):
    users = User.objects.exclude(id=request.user.id)  # Aafno account lai exclude garne
    return render(request, 'accounts/manage_users.html', {'users': users})

@login_required
@user_passes_test(superuser_required)
def update_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        is_staff = request.POST.get('is_staff') == 'on'
        is_superuser = request.POST.get('is_superuser') == 'on'
        
        user.is_staff = is_staff
        user.is_superuser = is_superuser
        user.save()
        
        messages.success(request, f'{user.username} role updated successfully.')
        return redirect('manage_users')
    
    return render(request, 'accounts/update_user.html', {'user': user})
