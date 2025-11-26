from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Category
from .forms import ReservationForm

def home(request):
    # Отримуємо всі категорії та страви для меню
    categories = Category.objects.prefetch_related('items').filter(items__is_visible=True).distinct()
    
    form = ReservationForm()

    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            form.save()
            # Додаємо повідомлення про успіх (виведемо його в HTML)
            messages.success(request, 'Дякуємо! Ваша заявка прийнята. Ми зателефонуємо вам для підтвердження.')
            return redirect('home') # Перезавантажуємо сторінку, щоб очистити форму
        else:
            messages.error(request, 'Виникла помилка. Перевірте введені дані.')

    context = {
        'categories': categories,
        'form': form
    }
    return render(request, 'index.html', context)