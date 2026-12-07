from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.urls import reverse



class PublishedManager(models.Manager):
    def get_queryset(self):
        return super(PublishedManager,self ).get_queryset().filter(status = 'published')

class Post(models.Model):

    STATUS_CHOICES = (
        ('draft', 'DRAFT'),
        ('published', 'PUBLISHED'),
    )
    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250, 
                            unique_for_date='publish')
    author = models.ForeignKey(User,
                               on_delete=models.CASCADE,
                               related_name='blog_post')
    body = models.TextField()
    publish = models.DateTimeField(default=timezone.now)
    created = models.DateTimeField(auto_now_add=timezone.now)
    updated = models.DateTimeField(auto_now=timezone.now)
    status = models.CharField(max_length=10,
                                choices=STATUS_CHOICES,
                                default='draft')

    class META:
        ordering = ('-published',)


    def __str__(self):
        return self.title

    objects = models.Manager() # default manager in django
    published = PublishedManager() # Custom Manager for query operating


    def get_absolute_url(self):
        return reverse(
            'post:post_detail',
            args=[
                self.publish.year,
                self.publish.month,
                self.publish.day,
                self.slug

            ]
        )

    

    
    
