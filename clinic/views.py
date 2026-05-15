from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group
from django.contrib import messages
from .models import Service, Doctor, Article, News, Review, FAQ
from .forms import AppointmentForm, ContactForm


def home(request):
    """Главная страница"""
    return render(request, 'home.html', {
        'services': Service.objects.all(),
        'doctors': Doctor.objects.all()[:4],
        'articles': Article.objects.all()[:3],
        'news': News.objects.all()[:3],
    })


def about(request):
    """Страница 'О клинике'"""
    return render(request, 'about.html')


def services(request):
    """Каталог услуг"""
    return render(request, 'services.html', {
        'services': Service.objects.all(),
    })


def doctors(request):
    """Список врачей"""
    return render(request, 'doctors.html', {
        'doctors': Doctor.objects.all(),
    })


def doctor_detail(request, slug):
    """Страница врача"""
    doctor = get_object_or_404(Doctor, slug=slug)
    return render(request, 'doctor_detail.html', {'doctor': doctor})


def articles(request):
    """Список статей"""
    return render(request, 'articles.html', {
        'articles': Article.objects.all(),
    })


def article_detail(request, slug):
    """Страница статьи"""
    article = get_object_or_404(Article, slug=slug)
    return render(request, 'article_detail.html', {'article': article})


def news_list(request):
    """Лента новостей"""
    return render(request, 'news.html', {
        'news_list': News.objects.all(),
    })


def news_detail(request, slug):
    """Страница новости"""
    item = get_object_or_404(News, slug=slug)
    return render(request, 'news_detail.html', {'item': item})


def appointment(request):
    """Онлайн-запись на приём"""
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ваша заявка на приём успешно отправлена! Мы свяжемся с вами для подтверждения.')
            return redirect('appointment')
    else:
        form = AppointmentForm()
    return render(request, 'appointment.html', {'form': form})


def contacts(request):
    """Страница контактов с формой обратной связи"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ваше сообщение отправлено! Мы ответим в ближайшее время.')
            return redirect('contacts')
    else:
        form = ContactForm()
    return render(request, 'contacts.html', {'form': form})


def search(request):
    """Поиск по сайту"""
    q = request.GET.get('q', '').strip()
    results = {}
    if q:
        results['services'] = Service.objects.filter(title__icontains=q)
        results['articles'] = Article.objects.filter(title__icontains=q)
        results['news'] = News.objects.filter(title__icontains=q)
        results['doctors'] = Doctor.objects.filter(full_name__icontains=q)
    return render(request, 'search.html', {'q': q, 'results': results})


def sitemap_page(request):
    """HTML-карта сайта"""
    return render(request, 'sitemap.html', {
        'services': Service.objects.all(),
        'doctors': Doctor.objects.all(),
        'articles': Article.objects.all(),
        'news_list': News.objects.all(),
    })


def reviews(request):
    """Страница отзывов"""
    return render(request, 'reviews.html', {
        'reviews': Review.objects.filter(is_published=True),
    })


def faq(request):
    """Страница FAQ"""
    return render(request, 'faq.html', {
        'faqs': FAQ.objects.all(),
    })


def prices(request):
    """Страница прайс-листа"""
    return render(request, 'prices.html', {
        'services': Service.objects.all(),
    })


def licenses(request):
    """Страница лицензий"""
    return render(request, 'licenses.html')


def register_view(request):
    """Регистрация нового пользователя"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Добавляем в группу Clients
            group, _ = Group.objects.get_or_create(name='Clients')
            user.groups.add(group)
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.username}! Регистрация прошла успешно.')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


def custom_404(request, exception):
    """Кастомная страница 404"""
    return render(request, '404.html', status=404)