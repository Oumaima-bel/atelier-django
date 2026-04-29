from django.shortcuts import render , redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm
from .forms import UserUpdateForm
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy


def signup( request ) :
    if request.method == "POST":
        form = RegisterForm ( request.POST )
        if form.is_valid () :
            user = form.save()
            login ( request , user )
            messages.success ( request , " Votre compte a été céer avec succès")
            return redirect ("profile")

    else :
        form = RegisterForm ()
    
    return render ( request , "registration/signup.html", {"form": form })

@login_required
def profile( request ) :
    return render ( request , "registration/profile.html")


@login_required
def profile_edit(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserUpdateForm(instance=request.user)

    return render(request, 'registration/profile_edit.html', {'form': form})




class CustomPasswordChangeView(PasswordChangeView):
    template_name = 'password_change.html'
    success_url = reverse_lazy('profile')

    def form_valid(self, form):
        messages.success(self.request, "Mot de passe modifié avec succès")
        return super().form_valid(form)