from django.urls import path
from . import views

app_name = 'intro_card'

urlpatterns = [
    path('hello/<str:name>/<int:age>/<str:intro>/', views.hello, name='intro')
]
