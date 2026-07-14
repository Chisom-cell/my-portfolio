from django.shortcuts import render, redirect, get_object_or_404
from datetime import datetime
from django.contrib import messages
from .models import Blog, Skill, Contact
from .forms import ContactForm, BlogForm  # Make sure this is BlogForm

# ==========================================
# 1. HOME PAGE
# ==========================================
def home(request):
    date = datetime.now()
    h = int(date.strftime('%H'))
    
    msg = 'Good '
    if h < 12:
        msg += 'morning'
    elif h < 16:
        msg += 'afternoon'
    elif h < 21:
        msg += 'evening'
    else:
        msg += 'night'
    
    # Uses your existing 'Blog' model that already has your data
    recent_blogs = Blog.objects.all().order_by('-date_created')[:3]  

    context = {
        'greeting': msg,
        'blogs': recent_blogs,
        'projects': [
            {'title': 'Todo Web App', 'desc': 'A tracking application built using pure Django.', 'tech': 'Django, SQLite'},
            {'title': 'Task Manager Dashboard', 'desc': 'A management system featuring complex context loops.', 'tech': 'Python, HTML, CSS'},
        ]
    }
    return render(request, 'home.html', context)

# ==========================================
# 2. ABOUT PAGE
# ==========================================
def about(request):
    context = {
        'name': 'Stella',
        'bio': 'I am a passionate web developer with experience in Django, Python, and other technologies.'
    }
    return render(request, 'about.html', context)

# ==========================================
# 3. CONTACT PAGE (CREATE)
# ==========================================
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        
        if form.is_valid():
            form.save()
            
            messages.success(request, "Thank you! Your message has been sent.")
            return redirect('contact')
    
    else:
        form = ContactForm()
        
    context = {
        'form': form,
        'email': 'iheuwachisom5@gmail.com',
        'github': 'https://github.com/Chisom-cell'
    }
    return render(request, 'contact.html', context)

# ==========================================
# 4. SKILLS PAGE (READ)
# ==========================================
def skills(request):
    skills_from_db = Skill.objects.all().order_by('-proficiency')
    context = {
        'my_skills': skills_from_db
    }
    return render(request, 'skills.html', context)

# ==========================================
# 5. BLOG PAGE (FULL CRUD)
# ==========================================

# READ (List)
def blog_list(request):
    blogs = Blog.objects.all().order_by('-date_created')
    return render(request, 'blog_list.html', {'blogs': blogs})

# READ (Detail)
def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    return render(request, 'blog_detail.html', {'blog': blog})

# CREATE
def blog_create(request):
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Blog post created successfully!")
            return redirect('blog_list')
    else:
        form = BlogForm()
    return render(request, 'blog_form.html', {'form': form, 'title': 'Create New Blog Post'})

# UPDATE
def blog_update(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()
            messages.success(request, "Blog post updated successfully!")
            return redirect('blog_detail', pk=blog.pk)
    else:
        form = BlogForm(instance=blog)
    return render(request, 'blog_form.html', {'form': form, 'title': 'Update Blog Post'})

# DELETE
def blog_delete(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        blog.delete()
        messages.success(request, "Blog post deleted successfully!")
        return redirect('blog_list')
    return render(request, 'blog_confirm_delete.html', {'blog': blog})