from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm, CustomAuthenticationForm, QrcodeForm
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import  csrf_exempt
from django.http import HttpResponse
import base64
from .models import Qrcode
# Create your views here.


def signup(request):
    if request.user.is_authenticated:
        return redirect('login')
        
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            
            return redirect('login')
            
        else:
            message.error(request, 'xayolikni tuzating.')
            
    else:
            form = CustomUserCreationForm()
            
    return render(request, 'registration/signup.html', {'form': form})
            
            
@login_required
def qr_generate_view(request):
    qr_code = None
    if request.method == 'POST':
        form = QrcodeForm(request.POST)
        print(form.errors)
        if form.is_valid():
            qr_code = form.save(commit=False)
            qr_code.user = request.user
            qr_code.generate_qr_image()
            qr_code.save()
           
    else:
        form = QrcodeForm()
    print('qr: ', qr_code)
    return render(request, 'qr_generator.html', {'qr_code': qr_code})
            
            
            
@csrf_exempt
def login_view(request):
    if request.user.is_authenticated:
        return redirect('qr_generator')
        
    if request.method == 'POST':
        print('data: ', request.POST)
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
        
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            print(username, password)
            user = authenticate(username=username, password=password)
            print('User: ', user)
            if user is not None:
            
                login(request, user)
                
                messages.success(request, 'Muvaffaqqiyatli kirdingiz')
                
                return redirect('qr_generator')
        else:
            messages.error(request, 'Login yoki parol xato')
            
    else:
            form = CustomAuthenticationForm()
            
    return render(request, 'registration/login.html', {'form': form})
            
            
            
            
def logout_view(request):
    logout(request)
    messages.info(request, 'Tizimdan muvaffaqiyatli chiqdingiz.')
    return redirect('login')
    
@login_required
def my_qr_codes(request):
    qr_codes = Qrcode.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'my_qr_codes.html', {'qr_codes': qr_codes})
    
    
@login_required
def save_qr_code(request):
    if request.method == 'POST':
        messages.success(request, 'Qrcode muvaffaqiyatli yaratildi')
    return redirect('qr_generator')

@login_required
def download_qr(request, qr_id):
    qr_code = Qrcode.objects.filter(id=qr_id).last()
    response = HttpResponse(
        base64.b64decode(qr_code.image_base64),
        content_type='image/png'
    )
    response['Content-Disposition'] = f'attachment; filename="qr-code-{qr_code.id}.png'
    return response
    
    
@login_required
def increment_view(request):
    qr_code = Qrcode.objects.filter(id=qr_id, user=request.user).last()
    qr_code.view_count += 1
    qr_code.save()
    return redirect('my_qr_codes')