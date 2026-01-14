"""
URL configuration for EcoShield project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path

from Eco import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.show),
    path('login', views.login),
    path('register', views.user_register),
    path('officer_register', views.officer_register),
    path('device_register/<int:idforest_office>', views.device_register),
    path('registration_link', views.registration_link),
    path('view_offices', views.view_offices),
    path('edit_office/<int:office_id>',views.edit_office),
    path('delete_office/<int:office_id>',views.delete_office),
    path('view_devices',views.view_devices),
    path('edit_device/<int:device_id>',views.edit_device),
    path('delete_device/<int:device_id>',views.delete_device),
    path('admin_home', views.admin_home),
    path('user_home', views.user_home),
    path('logout', views.logout),
    path('animal_presence_count/', views.animal_presence_count, name='animal_presence_count'),
    path('view_animal',views.view_animal),
    path('view_alert/<int:device_id>/',views.view_alerts),
    path("view_map/<int:device_id>/", views.view_map, name="view_map"),
    path("view_problems/<int:device_id>/", views.view_problems, name="view_problems"),
    # path("view_fire",views.view_fire),

    # path('dashboard',views.dashboard_counts),
    # path('story', views.story_view, name="story"),

]
