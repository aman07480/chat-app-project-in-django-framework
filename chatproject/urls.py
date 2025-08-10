from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.contrib.auth import views as auth_views
from chatapp import views  # signup view yaha se import hoga

urlpatterns = [
    path('admin/', admin.site.urls),

    # Login / Logout
   path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),

    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Chat URLs
    path('chat/', include('chatapp.urls')),

    path('', RedirectView.as_view(url='/chat/')),
]
