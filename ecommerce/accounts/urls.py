from django.urls import path, reverse_lazy
from . import views
from .views import CustomPasswordChangeView

urlpatterns = [
    path ("signup/", views.signup , name ="signup"),
    path ("profile/", views.profile , name ="profile"),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('password-change/', CustomPasswordChangeView.as_view(), name='password_change')
]