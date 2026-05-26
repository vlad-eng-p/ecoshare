"""
URL configuration for ecoshare project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.contrib import admin
from django.urls import include, path

from core.views import (register_view, login_view, home_view, add_resource_view, request_loan_view, dashboard_view,
                        manage_loan_view, complete_loan_view, my_resources_view, delete_resource_view, logout_view )

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'), # Acesta va repara eroarea NoReverseMatch
    path('', home_view, name='home'), # Pagina principală
    path('add_resource/', add_resource_view, name='add_resource'),
    path('request-loan/<int:pk>/', request_loan_view, name='request_loan'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('manage-loan/<int:pk>/<str:action>/', manage_loan_view, name='manage_loan'),
    path('complete-loan/<int:pk>/', complete_loan_view, name='complete_loan'),
    path('my-resources/', my_resources_view, name='my_resources'),
    path('delete-resource/<int:pk>/', delete_resource_view, name='delete_resource'),
    path('logout/', logout_view, name='logout'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)