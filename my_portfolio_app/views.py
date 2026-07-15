from django.shortcuts import render, redirect, get_object_or_404
from datetime import datetime
from django.contrib import messages
from .models import Blog, Skill, Contact
from .forms import ContactForm, BlogForm  # Make sure this is BlogForm

from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages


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
# 3. CONTACT PAGE (SECURED)
# ==========================================
@login_required 
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save() # Saves the message to the database
            messages.success(request, "Thank you! Your message has been sent.")
            return redirect('contact') # Clears the form cleanly
        else:
            messages.error(request, "Failed to send message. Please correct the form errors.")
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
def blog_list(request):
    blogs = Blog.objects.all().order_by('-date_created')
    return render(request, 'blog_list.html', {'blogs': blogs})

def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    return render(request, 'blog_detail.html', {'blog': blog})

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

def blog_delete(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        blog.delete()
        messages.success(request, "Blog post deleted successfully!")
        return redirect('blog_list')
    return render(request, 'blog_confirm_delete.html', {'blog': blog})

# ==========================================
# 6. AUTHENTICATION VIEWS
# ==========================================
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')     
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)   
            messages.success(request, "Registration successful!")
            return redirect('home')
        else:
            messages.error(request, "Unsuccessful registration. Invalid information.")
    else: 
        form = UserCreationForm()
        
    return render(request, 'register.html', {'form': form})   
            
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"You are now logged in as {username}.")
                return redirect('home')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
        
    # FIX: Moved outside the POST check block so GET requests can load the page!
    return render(request, 'auth/login.html', {'form': form})
    
@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect('login')
