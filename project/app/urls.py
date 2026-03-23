from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [

    path('',views.index,name='index'),
    path('qrcode/',views.qr,name='qr'),
    path('features/',views.features,name='features'),
    path('aboutus/',views.about,name='about'),
    path('contactus/',views.contact,name='contact'),
    path('contactinfo/',views.info,name='info'),
    path('home/',views.home,name='home'),
    path('signup/', views.signup, name='signup'),
    path('chatbot/', views.chatbot, name='bot'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('reset-password/', views.reset_password, name='reset_password'),

#pdf upload
    path('display/',views.display,name='display'),
    path('upload/', views.upload_file, name="upload_file"),
    path('update/<int:file_id>/', views.update_file, name="update_file"),
    path('delete/<int:file_id>/', views.delete_file, name="delete_file"),



]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)