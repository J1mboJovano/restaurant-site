from django.db import models

# Категорія (наприклад: Закуски, Основні страви, Напої)
class Category(models.Model):
    name = models.CharField("Назва категорії", max_length=100)
    order = models.IntegerField("Порядок відображення", default=0)

    class Meta:
        verbose_name = "Категорія"
        verbose_name_plural = "Категорії"
        ordering = ['order']

    def __str__(self):
        return self.name

# Страва
class MenuItem(models.Model):
    category = models.ForeignKey(Category, related_name='items', on_delete=models.CASCADE, verbose_name="Категорія")
    name = models.CharField("Назва страви", max_length=100)
    description = models.TextField("Опис", blank=True)
    price = models.DecimalField("Ціна", max_digits=6, decimal_places=0) # 0 знаків після коми для гривень
    image = models.ImageField("Фото", upload_to='menu_images/', blank=True, null=True)
    is_visible = models.BooleanField("Відображати на сайті", default=True)

    class Meta:
        verbose_name = "Страва"
        verbose_name_plural = "Страви"

    def __str__(self):
        return self.name

# Бронювання столика
class Reservation(models.Model):
    name = models.CharField("Ім'я клієнта", max_length=100)
    phone = models.CharField("Телефон", max_length=20)
    email = models.EmailField("Email", blank=True)
    date = models.DateTimeField("Дата та час візиту")
    guests = models.PositiveIntegerField("Кількість гостей")
    message = models.TextField("Побажання", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_confirmed = models.BooleanField("Підтверджено", default=False)

    class Meta:
        verbose_name = "Бронювання"
        verbose_name_plural = "Бронювання"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.date.strftime('%d.%m %H:%M')}"