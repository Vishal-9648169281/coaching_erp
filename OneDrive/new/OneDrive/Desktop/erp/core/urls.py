from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

def home_redirect(request):
    return redirect('register')

urlpatterns = [
    path('admin/', admin.site.urls),

    # 👇 ROOT URL REDIRECT
    path('', home_redirect),

    path('', include('accounts.urls')),
    path('student/', include('studentpanel.urls')),
    path('admin-panel/', include('adminpanel.urls')),
]

