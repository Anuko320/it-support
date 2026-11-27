from django.db import models


class Ticket(models.Model):
    PRIORITY_CHOICES = [
        ("low", "Низкий"),
        ("medium", "Средний"),
        ("high", "Высокий"),
    ]
    STATUS_CHOICES = [
        ("new", "Новая"),
        ("in_progress", "В работе"),
        ("done", "Закрыта"),
    ]

    title = models.CharField("Тема", max_length=200)
    description = models.TextField("Описание")
    priority = models.CharField("Приоритет", max_length=10, choices=PRIORITY_CHOICES, default="medium")
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title