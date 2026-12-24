from django.http import HttpResponse
from django.shortcuts import render
from django.urls import include, path

urlpatterns = [
    path('', include('eps_commons.urls')),
    path('base/', lambda request: render(request, 'eps_commons/base.html'), name='base'),
    path('ping/', lambda request: HttpResponse('ok'), name='ping'),
]
