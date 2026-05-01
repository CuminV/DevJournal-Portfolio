from django.urls import path
from . import views

app_name = 'projects'
urlpatterns = [
    path('', views.project_list, name='index'),
    path('<slug:slug>/', views.project_detail, name='project_detail'),
]
