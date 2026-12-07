from django.urls import path
from . import views, apps

app_name = apps.app_name

urlpatterns = [
    path('', views.FilesListView.as_view(), name='files-list'),
]
