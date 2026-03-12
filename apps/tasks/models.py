from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from apps.devices.models import Device


class Task(models.Model):
    PRIORITY_CHOICES = (
        ('low', '低'),
        ('medium', '中'),
        ('high', '高'),
    )

    STATUS_CHOICES = (
        ('pending', '待处理'),
        ('in_progress', '进行中'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    )

    title = models.CharField(max_length=200, verbose_name='任务标题')
    description = models.TextField(blank=True, default='', verbose_name='任务描述')
    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name='关联设备'
    )
    assignee = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_tasks',
        verbose_name='执行人'
    )
    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='medium',
        verbose_name='优先级'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name='任务状态'
    )
    deadline = models.DateTimeField(null=True, blank=True, verbose_name='截止时间')
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_tasks',
        verbose_name='创建人'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'tasks'
        verbose_name = '巡检任务'
        verbose_name_plural = '巡检任务'
        ordering = ['-created_at']

    def __str__(self):
        return self.title