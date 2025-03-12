
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('', views.homePage, name='homePage'),
    path('recipepage/', views.ourRecipes, name='ourRecipes'),
    path('contact/', views.contact, name='contactUs'),
    
    path("accounts/", include("accounts.urls")), #link to accounts
    path("recipes/", include("recipes.urls")),  # Link to the recipes app
 
    
    path("__reload__/", include("django_browser_reload.urls"))
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


