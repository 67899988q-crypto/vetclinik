from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('doctors/', views.doctors, name='doctors'),
    path('doctors/<slug:slug>/', views.doctor_detail, name='doctor_detail'),
    path('articles/', views.articles, name='articles'),
    path('articles/<slug:slug>/', views.article_detail, name='article_detail'),
    path('news/', views.news_list, name='news'),
    path('news/<slug:slug>/', views.news_detail, name='news_detail'),
    path('appointment/', views.appointment, name='appointment'),
    path('contacts/', views.contacts, name='contacts'),
    path('search/', views.search, name='search'),
    path('sitemap/', views.sitemap_page, name='sitemap_page'),
    path('reviews/', views.reviews, name='reviews'),
    path('faq/', views.faq, name='faq'),
    path('prices/', views.prices, name='prices'),
    path('licenses/', views.licenses, name='licenses'),
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/register/', views.register_view, name='register'),
]