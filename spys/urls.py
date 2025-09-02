from django.urls import path
from . import views

urlpatterns = [
    path('spy-list-plain/', views.spyListPlainView.as_view(), name='spy-list-plain'),
    path('spy-list-encrypted/', views.spyListEncryptedView.as_view(), name='spy-list-encrypted'),
    path('decrypt-spy-list/', views.DecryptSpyList.as_view(), name='decrypt-spy-list')


]