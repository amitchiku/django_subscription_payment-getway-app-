from django.contrib import admin
from django.urls import path
from chiku import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homepage, name='index'),
    path('contactus/', views.contactus, name='contact'),
    path('price/', views.price, name='price'),
    path('price/<slug:courseid>/', views.coursedetails, name='coursedetails'),
    path('feature/', views.feature, name='feature'),
    path('home/', views.home, name='home'),
    path('submitform/', views.submitform, name='submitform'),
    path('calculator/', views.calculator, name='calculator'),
]
