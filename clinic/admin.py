from django.contrib import admin
from .models import Service, Doctor, Article, News, Appointment, ContactMessage, Review, FAQ


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'icon')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title',)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'specialty', 'experience_years')
    prepopulated_fields = {'slug': ('full_name',)}
    search_fields = ('full_name', 'specialty')


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('author', 'created_at')
    search_fields = ('title', 'content')


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title',)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'pet_name', 'service', 'status', 'preferred_date', 'created_at')
    list_filter = ('status', 'preferred_date')
    search_fields = ('client_name', 'phone')
    list_editable = ('status',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'email', 'created_at', 'is_read')
    list_filter = ('is_read',)
    search_fields = ('name', 'email', 'subject')
    list_editable = ('is_read',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'rating', 'is_published', 'created_at')
    list_filter = ('is_published', 'rating')
    list_editable = ('is_published',)


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order')
    list_editable = ('order',)