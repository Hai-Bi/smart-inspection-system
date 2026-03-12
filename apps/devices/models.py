from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class Device(models.Model):
    DEVICE_TYPE_CHOICES = (
        ('drone', '无人机'),
        ('camera', '摄像头'),
        ('sensor', '传感器'),
        ('robot', '巡检机器人'),
    )

    STATUS_CHOICES = (
        ('idle', '空闲'),
        ('running', '运行中'),
        ('maintenance', '维护中'),
        ('offline', '离线'),
    )

    name = models.CharField(max_length=100, verbose_name='设备名称')
    code = models.CharField(max_length=50, unique=True, verbose_name='设备编号')
    device_type = models.CharField(max_length=20, choices=DEVICE_TYPE_CHOICES, verbose_name='设备类型')
    location = models.CharField(max_length=255, blank=True, default='', verbose_name='位置')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='idle', verbose_name='状态')
    description = models.TextField(blank=True, default='', verbose_name='描述')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='devices', verbose_name='创建人')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'devices'
        verbose_name = '设备'
        verbose_name_plural = '设备'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name}({self.code})'