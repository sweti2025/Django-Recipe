
# from django.contrib import admin
# from django.urls import path
# from mnr import views

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     #  path('', views.homePage),
#     # path('about-us/', views.aboutUs),
#     # path('course/', views.course),
#     # path('course/<int:courseid>', views.course)
#     path('', views.homePage),
#     path('recipes/', views.ourRecipes),
#     path('contact/', views.contactUs),
# ]
# from django.urls import path
# from . import views

from django.urls import path
from . import views

urlpatterns = [
    path('', views.homePage, name='homePage'),
    path('recipes/', views.ourRecipes, name='ourRecipes'),
    path('contact/', views.contact, name='contactUs'),
    path('course/<str:course>/', views.course, name='course'),
]
