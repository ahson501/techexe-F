"""
URL configuration for techexeapp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# techexeapp/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('TechExe/', include('TechExe.urls')),
    path('blog/', include('blog.urls')),
    path('ckeditor/', include('ckeditor_uploader.urls')),
    path('', include('home.urls', namespace='home')),  # Register the 'home' namespace here
    path('portfolio/', include('portfolio.urls')),
    path('complaints/', include('complaints.urls')),
    path('a_a_plants', include('a_a_plants.urls')),  # Include app-level URLs
    path('AAPlants/', include('AAPlants.urls')),  # Include app URLs
    path('iccbs/', include('iccbs.urls')),  # Include app URLs
    path('lab_workflow/', include('lab_workflow.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('workflow/', include('core_workflow.urls')),
    path('it-services/', include('it_services.urls')),
    path('LMS/', include('LMS.urls')),
    path('LIMS/', include('LIMS.urls')),
] 

if settings.DEBUG:
     urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
