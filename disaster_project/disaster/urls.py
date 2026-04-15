from django.contrib import admin
from django.urls import path
from disaster import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('home/', views.home, name='home'),
    path('report/', views.report, name='report'),
    path('success/', views.success_view, name='success'),
    path('view_reports/', views.view_reports, name='view_reports'),
    path('logout/', views.logout_user, name='logout'),
    path('admin/', admin.site.urls),
]