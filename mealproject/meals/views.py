from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def login_page(request):
    return render(request, 'login.html')

def admin_dashboard(request):
    return render(request, 'admin-dashboard.html')

def admin_report(request):
    return render(request, 'admin-report.html')

def admin_report_daily(request):
    return render(request, 'admin-report-daily.html')

def admin_report_complete(request):
    return render(request, 'admin-report-complete.html')

def user_dashboard(request):
    return render(request, 'user-dashboard.html')

def user_history(request):
    return render(request, 'user-history.html')
