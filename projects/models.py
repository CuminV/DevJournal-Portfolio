from django.db import models

class Technology(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    
    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    
    short_description = models.TextField(blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    image = models.ImageField(upload_to='project/main/', blank=True, null=True)
    url = models.URLField(blank=True)
    
    technologies = models.ManyToManyField(Technology, related_name='projects', blank=True)
    
    project_target = models.TextField(blank=True)
    main_functionality = models.TextField(blank=True)
    project_architecture = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'
        
    def __str__(self):
        return self.title
    
    
class ProjectImage(models.Model):
    project = models.ForeignKey('Project', on_delete=models.CASCADE, related_name='project_images')
    image = models.ImageField(upload_to='project/gallery/')
        
    def __str__(self):
        return f"{self.project.title} image #{self.id}"

