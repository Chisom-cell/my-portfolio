from django.db import models

# ==========================================
# 1. CONTACT MODEL
# ==========================================
class Contact(models.Model):
    full_name = models.CharField(max_length=200)
    subject = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_created']
        verbose_name_plural = 'Contact Messages'
        
    def __str__(self):
        return f"{self.full_name} - {self.subject}"

# ==========================================
# 2. BLOG MODEL
# ==========================================
class Blog(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(help_text="A short summary of the blog post.")
    content = models.TextField()
    image = models.ImageField(upload_to='blog_images/', blank=True, null=True)
    date_created = models.DateField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_created']
        
    def __str__(self):
        return self.title

# ==========================================
# 3. SKILL MODEL
# ==========================================
class Skill(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, default='fas fa-code', help_text="e.g., 'fab fa-python' for FontAwesome")
    proficiency = models.IntegerField(default=80, help_text="Percentage 0-100")
                                      
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Skills'
        
    def __str__(self):
        return f"{self.name} ({self.proficiency}%)"