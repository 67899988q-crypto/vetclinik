from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Service(models.Model):
    """Модель услуги ветеринарной клиники"""
    title = models.CharField('Название', max_length=200)
    slug = models.SlugField('URL-имя', unique=True)
    icon = models.CharField('Иконка (эмоджи)', max_length=10, default='🐾')
    short_description = models.CharField('Краткое описание', max_length=300)
    description = models.TextField('Полное описание')
    price = models.PositiveIntegerField('Цена, ₽')

    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'
        ordering = ['title']

    def __str__(self):
        return self.title


class Doctor(models.Model):
    """Модель ветеринарного врача"""
    full_name = models.CharField('ФИО', max_length=200)
    slug = models.SlugField('URL-имя', unique=True)
    specialty = models.CharField('Специальность', max_length=200)
    experience_years = models.PositiveIntegerField('Стаж (лет)')
    education = models.TextField('Образование')
    bio = models.TextField('О враче')

    class Meta:
        verbose_name = 'Врач'
        verbose_name_plural = 'Врачи'
        ordering = ['full_name']

    def __str__(self):
        return self.full_name

    def get_absolute_url(self):
        return reverse('doctor_detail', kwargs={'slug': self.slug})


class Article(models.Model):
    """Модель полезной статьи"""
    title = models.CharField('Заголовок', max_length=300)
    slug = models.SlugField('URL-имя', unique=True)
    summary = models.CharField('Аннотация', max_length=500)
    content = models.TextField('Содержание')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='Автор')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('article_detail', kwargs={'slug': self.slug})


class News(models.Model):
    """Модель новости клиники"""
    title = models.CharField('Заголовок', max_length=300)
    slug = models.SlugField('URL-имя', unique=True)
    summary = models.CharField('Аннотация', max_length=500)
    content = models.TextField('Содержание')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('news_detail', kwargs={'slug': self.slug})


class Appointment(models.Model):
    """Модель заявки на приём"""
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('confirmed', 'Подтверждена'),
        ('completed', 'Завершена'),
        ('cancelled', 'Отменена'),
    ]
    client_name = models.CharField('Имя клиента', max_length=200)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email', blank=True)
    pet_name = models.CharField('Кличка питомца', max_length=100)
    pet_type = models.CharField('Вид животного', max_length=100, default='')
    symptoms = models.TextField('Описание симптомов / причина визита')
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Услуга')
    preferred_date = models.DateField('Желаемая дата', null=True, blank=True)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField('Дата заявки', auto_now_add=True)

    class Meta:
        verbose_name = 'Заявка на приём'
        verbose_name_plural = 'Заявки на приём'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.client_name} — {self.pet_name} ({self.get_status_display()})'


class ContactMessage(models.Model):
    """Модель сообщения обратной связи"""
    name = models.CharField('Имя', max_length=200)
    email = models.EmailField('Email')
    subject = models.CharField('Тема', max_length=300)
    message = models.TextField('Сообщение')
    created_at = models.DateTimeField('Дата отправки', auto_now_add=True)
    is_read = models.BooleanField('Прочитано', default=False)

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name}: {self.subject}'


class Review(models.Model):
    """Модель отзыва"""
    author_name = models.CharField('Имя автора', max_length=200)
    pet_name = models.CharField('Кличка питомца', max_length=100)
    text = models.TextField('Текст отзыва')
    rating = models.PositiveIntegerField('Оценка (1-5)', default=5)
    created_at = models.DateTimeField('Дата', auto_now_add=True)
    is_published = models.BooleanField('Опубликован', default=True)

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.author_name} — {self.rating}★'


class FAQ(models.Model):
    """Модель часто задаваемых вопросов"""
    question = models.CharField('Вопрос', max_length=500)
    answer = models.TextField('Ответ')
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Вопрос-Ответ'
        verbose_name_plural = 'FAQ'
        ordering = ['order']

    def __str__(self):
        return self.question