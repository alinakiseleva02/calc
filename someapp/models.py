from django.db import models

class Calculation(models.Model):
    OPERATION_CHOICES = [
        ('+', 'Сложение'),
        ('-', 'Вычитание'),
        ('*', 'Умножение'),
        ('/', 'Деление'),
    ]
    
    number1 = models.FloatField(verbose_name="Первое число")
    number2 = models.FloatField(verbose_name="Второе число")
    operation = models.CharField(
        max_length=1, 
        choices=OPERATION_CHOICES,
        verbose_name="Операция"
    )
    result = models.FloatField(verbose_name="Результат")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    
    def __str__(self):
        return f"{self.number1} {self.operation} {self.number2} = {self.result}"
    
    class Meta:
        verbose_name = "Подсчет"
        verbose_name_plural = "Подсчет"
        ordering = ['-created_at']