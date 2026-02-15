"""
URL configuration for kemach_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from django.conf import settings
from django.conf.urls.static import static
from kemachApp.views import (
    MachineryViewSet, 
    TestDriveViewSet, 
    HomeSliderViewset, 
    NearestShowroomViewSet, 
    ServiceViewSet,
    AttachmentsViewSet,
    PartsViewset,
    ContactViewSet,
    CommentViewSet,
    SmapleAPIView
)


router = DefaultRouter()
router.register(r'machineries', MachineryViewSet, basename='machinery')
router.register(r'test-drive', TestDriveViewSet, basename='test-drive')
router.register(r'home-slider', HomeSliderViewset, basename='home-slider')
router.register(r'nearest-showroom', NearestShowroomViewSet, basename='nearest-showroom')
router.register(r'service', ServiceViewSet, basename='service')
router.register(r'attachments', AttachmentsViewSet, basename='attachments')
router.register(r'parts', PartsViewset, basename='parts')
router.register(r'contact', ContactViewSet, basename='contact')
router.register(r'comment', CommentViewSet, basename='comment')

urlpatterns = [
    path('grappelli/', include('grappelli.urls')), # grappelli URLS
    path('admin/', admin.site.urls),
    path('nested_admin/', include('nested_admin.urls')),
    
    path('', include(router.urls)),
    path('tinymce/', include('tinymce.urls')),
    path('sample/', SmapleAPIView.as_view(), name='sample'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)