from django.urls import path

from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('qr_code/', views.qr_generate_view, name='qr_generator'),
    path('signup/', views.signup, name='signup'),
    path('logout', views.logout_view, name='logout'),
    path('my-qr-codes/', views.my_qr_codes, name='my_qr_codes'),
    path('save-qr/', views.save_qr_code, name='save_qr_code'),
    path('download/<int:qr_id>/', views.download_qr, name='download_qr'),
    path('increment-view/<int:qr_id>/', views.increment_view, name='increment_view')
]