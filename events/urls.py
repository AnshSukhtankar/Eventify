from django.urls import path
from . import views

urlpatterns = [
    path('', views.role_selection),

    path('login/', views.user_login),
    path('register/', views.register),
    path('logout/', views.user_logout),

    path('admin-login/', views.admin_login),

    path('events/', views.events),
    path('events/<int:id>/', views.event_detail),
    path('create/', views.create_event),
    path('register-event/<int:id>/', views.register_event),
    path('admin-dashboard/', views.admin_dashboard),
]