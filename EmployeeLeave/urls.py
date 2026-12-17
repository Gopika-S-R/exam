"""
URL configuration for EmployeeLeave project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from employeeApp.views import UserRegisterView,LeaveCreateView,LeaveListView,RetrieveLeaveView,UpdateLeaveView,DeleteLeaveView
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',UserRegisterView.as_view()),
    path('login/',obtain_auth_token),
    path('create/',LeaveCreateView.as_view()),
    path('list/',LeaveListView.as_view()),
    path('retrieve/<int:pk>',RetrieveLeaveView.as_view()),
    path('updateleave/<int:pk>',UpdateLeaveView.as_view()),
    path('deleteleave/<int:pk>',DeleteLeaveView.as_view())
]
