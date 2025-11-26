from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Landing page
    path('login/', views.login_page, name='login'),

    # Admin pages
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-report/', views.admin_report, name='admin_report'),
    path('admin-report-daily/', views.admin_report_daily, name='admin_report_daily'),
    path('admin-report-complete/', views.admin_report_complete, name='admin_report_complete'),

    # User pages
    path('user-dashboard/', views.user_dashboard, name='user_dashboard'),
    path('user-history/', views.user_history, name='user_history'),
]
