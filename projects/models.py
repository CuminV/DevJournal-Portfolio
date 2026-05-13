from django.db import models
from django.utils.translation import gettext as _
from cloudinary.models import CloudinaryField

class Technology(models.Model):
    name = models.CharField(max_length=50)
    image = CloudinaryField('image', blank=True, null=True)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    visible = models.BooleanField(default=True)
    def __str__(self):
        return _(self.name)

class Project(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    visible = models.BooleanField(default=True)

    short_description = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    image = CloudinaryField('Image', blank=True, null=True, folder='project/main_images/')
    url = models.URLField(blank=True)
    url_git = models.URLField(blank=True)
    
    technologies = models.ManyToManyField(Technology, related_name='projects', blank=True)
    
    project_target = models.TextField(blank=True)
    main_functionality = models.TextField(blank=True)
    project_architecture = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = _('Project')
        verbose_name_plural = _('Projects')
        
    def __str__(self):
        return _(self.title)
    
    
class ProjectImage(models.Model):
    project = models.ForeignKey('Project', on_delete=models.CASCADE, related_name='project_images')
    image = CloudinaryField('Image', blank=True, null=True, folder='project/gallery/')
        
    def __str__(self):
        return _(f"{self.project.title} image #{self.id}")

