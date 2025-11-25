from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('test-sync/', views.test_sync_signal, name='test_sync'),
    path('test-thread/', views.test_signal_thread, name='test_thread'),
    path('test-transaction/', views.test_signal_transaction, name='test_transaction'),
    path('test-rectangle/', views.test_rectangle_class, name='test_rectangle'),
]