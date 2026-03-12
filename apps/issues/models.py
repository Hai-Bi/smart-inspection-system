from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from apps.tasks.models import Task
from apps.devices.models import Device


class Issue(models.Model):
    SEVERITY_CHOICES = (
        ('low', '低'),
        ('medium', '中'),
        ('high', '高'),
        ('critical', '严重'),
    )

    STATUS_CHOICES = (
        ('open', '待处理'),
        ('processing', '处理中'),
        ('resolved', '已解决'),
        ('closed', '已关闭'),
    )

    title = models.CharField(max_length=200, verbose_name='问题标题')
    description = models.TextField(blank=True, default='', verbose_name='问题描述')
    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name='issues',
        verbose_name='关联任务'
    )
    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE,
        related_name='issues',
        verbose_name='关联设备'
    )
    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
        default='medium',
        verbose_name='严重程度'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='open',
        verbose_name='问题状态'
    )
    image = models.ImageField(upload_to='issues/', null=True, blank=True, verbose_name='问题图片')
    reported_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reported_issues',
        verbose_name='上报人'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'issues'
        verbose_name = '异常记录'
        verbose_name_plural = '异常记录'
        ordering = ['-created_at']

    def __str__(self):
        return self.title