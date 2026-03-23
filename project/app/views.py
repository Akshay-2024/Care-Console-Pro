from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import CustomUser,FileUpload
from django.contrib import messages
import random
from django.core.mail import send_mail
from django.contrib.auth import get_user_model

User = get_user_model()
otp_storage = {}  

# Create your views here.
def index(request):
    return render (request,'index.html')
def qr(request):
    return render (request,'qr.html')
def features(request):
    return render (request,'features.html')

def about(request):
    return render (request,'about.html')
def contact(request):
    return render (request,'contact.html')
def info(request):
    return render (request,'info.html')
def home(request):

    return render (request,'home.html')

def chatbot(request):
    return render(request,'chatbot.html')

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']
        phone_number = request.POST['phone_number']

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('signup')
        if CustomUser.objects.filter(email=email).exists() :
            messages.error(request, " email id already exists!")
            return redirect('signup')
        if CustomUser.objects.filter(phone_number=phone_number).exists() :
            messages.error(request, " phone number already exists!")
            return redirect('signup')

        user = CustomUser.objects.create_user(username=username, password=password, email=email, phone_number=phone_number)
        user.save()
        messages.success(request, "Signup successful! Please log in.")
        return redirect('login')

    return render(request, 'signup.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password!")
            return redirect('login')

    return render(request, 'login.html')

@login_required
def home(request):
    user_files = FileUpload.objects.filter(user=request.user)  
    return render(request, 'home.html', {'user': request.user,'user_files': user_files})

def user_logout(request):
    logout(request)
    return redirect('login')

def forgot_password(request):
    if request.method == 'POST':
        email = request.POST['email']
        user = User.objects.filter(email=email).first()

        if user:
            otp = random.randint(100000, 999999)  
            otp_storage[email] = otp  
            send_mail(
                'Password Reset OTP',
                f'USERNAME:{user.username},Your OTP is {otp}',
                'your-email@gmail.com',  
                [email],  
                fail_silently=False,
            )
            request.session['reset_email'] = email  
            messages.success(request, "OTP sent to your email!")
            return redirect('verify_otp')
        else:
            messages.error(request, "Email not found!")
    
    return render(request, 'forgot_password.html')

def verify_otp(request):
    if request.method == 'POST':
        email = request.session.get('reset_email')
        entered_otp = request.POST['otp']
        
        if email and otp_storage.get(email) == int(entered_otp):
            messages.success(request, "OTP verified! You can now reset your password.")
            return redirect('reset_password')
        else:
            messages.error(request, "Invalid OTP!")
    
    return render(request, 'verify_otp.html')

def reset_password(request):
    email = request.session.get('reset_email')

    if request.method == 'POST' and email:
        new_password = request.POST['password']
        user = User.objects.filter(email=email).first()
        
        if user:
            user.set_password(new_password)
            user.save()
            messages.success(request, "Password changed successfully! Please log in.")
            del request.session['reset_email']  
            return redirect('login')
        else:
            messages.error(request, "User not found!")

    return render(request, 'reset_password.html')


@login_required
def display(request):
    user_files = FileUpload.objects.filter(user=request.user)  
    return render(request, 'index2.html', {'user_files': user_files})
@login_required
def upload_file(request):
    if request.method == 'POST' and request.FILES.get('file'):
        title = request.POST.get('title')
        description = request.POST.get('description')
        uploaded_file = request.FILES['file']
        FileUpload.objects.create(user=request.user, title=title, description=description, file=uploaded_file)
        return redirect('home')
    return render(request, 'upload.html')
@login_required
def update_file(request, file_id):
    file_instance = get_object_or_404(FileUpload, id=file_id, user=request.user)
    
    if request.method == 'POST':
        file_instance.title = request.POST.get('title')
        file_instance.description = request.POST.get('description')
        if 'file' in request.FILES:
            file_instance.file = request.FILES['file']
        file_instance.save()
        return redirect('home')

    return render(request, 'update.html', {'file': file_instance})
@login_required
def delete_file(request, file_id):
    file_instance = get_object_or_404(FileUpload, id=file_id, user=request.user)
    file_instance.delete()
    return redirect('home')