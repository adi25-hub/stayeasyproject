from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from datetime import datetime
from .models import Hotel, Review, Booking
from accounts.models import User


def home(request):
    hotels = Hotel.objects.filter(approved=True)[:6]
    return render(request, 'home.html', {'hotels': hotels})


def hotels_list(request):
    city = request.GET.get('city', '')
    min_rating = request.GET.get('min_rating', '')
    hotels = Hotel.objects.filter(approved=True)
    if city:
        hotels = hotels.filter(Q(city__icontains=city) | Q(name__icontains=city))
    if min_rating:
        hotels = hotels.filter(rating__gte=float(min_rating))
    return render(request, 'hotels.html', {'hotels': hotels, 'request': request})


def hotel_detail(request, hotel_id):
    hotel = get_object_or_404(Hotel, id=hotel_id)
    reviews = hotel.reviews.all()
    
    if request.method == 'POST':
        if request.POST.get('check_in') and request.POST.get('check_out'):
            if not request.user.is_authenticated:
                messages.error(request, 'Please login to book a hotel.')
                return redirect('login')
            
            check_in = request.POST.get('check_in')
            check_out = request.POST.get('check_out')
            guests = request.POST.get('guests', 1)
            
            try:
                check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
                check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
                
                if check_in_date >= check_out_date:
                    messages.error(request, 'Check-out must be after check-in.')
                elif check_in_date < timezone.now().date():
                    messages.error(request, 'Check-in cannot be in the past.')
                else:
                    price_per_night = hotel.price_per_night
                    num_nights = (check_out_date - check_in_date).days
                    total_price = price_per_night * num_nights * int(guests)
                    
                    Booking.objects.create(
                        hotel=hotel, user=request.user,
                        check_in=check_in_date, check_out=check_out_date,
                        guests=int(guests), total_price=total_price, status='pending'
                    )
                    messages.success(request, f'Booking created! Total: ${total_price}')
            except ValueError:
                messages.error(request, 'Invalid date format.')
        
        elif request.POST.get('rating') and request.POST.get('comment'):
            if not request.user.is_authenticated:
                messages.error(request, 'Please login to review.')
                return redirect('login')
            
            rating = request.POST.get('rating')
            comment = request.POST.get('comment')
            
            if rating and comment:
                Review.objects.create(
                    hotel=hotel, user=request.user,
                    rating=int(rating), comment=comment
                )
                messages.success(request, 'Review submitted!')
                
                from django.db.models import Avg
                avg_rating = hotel.reviews.aggregate(Avg('rating'))['rating__avg']
                if avg_rating:
                    hotel.rating = round(avg_rating, 1)
                    hotel.save()
    
    return render(request, 'hotel_detail.html', {'hotel': hotel, 'reviews': reviews})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect(request.GET.get('next', 'dashboard'))
        else:
            messages.error(request, 'Invalid credentials.')
    
    return render(request, 'login.html')


def user_register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        role = request.POST.get('role')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username exists.')
            return render(request, 'register.html')
        
        User.objects.create_user(
            username=username, email=email, password=password1,
            first_name=first_name, last_name=last_name, phone=phone, role=role
        )
        messages.success(request, 'Account created! Please login.')
        return redirect('login')
    
    return render(request, 'register.html')


@login_required
def user_logout(request):
    logout(request)
    messages.info(request, 'Logged out.')
    return redirect('home')


@login_required
def dashboard(request):
    hotels = Hotel.objects.filter(owner=request.user) if request.user.role == 'owner' else []
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'dashboard.html', {'hotels': hotels, 'bookings': bookings})


@login_required
def delete_hotel(request, hotel_id):
    """Delete a hotel (only for owner who owns the hotel or admin)"""
    hotel = get_object_or_404(Hotel, id=hotel_id)
    
    # Check if user is the owner or is a superuser/admin
    if hotel.owner != request.user and not request.user.is_superuser:
        messages.error(request, 'You do not have permission to delete this hotel.')
        return redirect('dashboard')
    
    if request.method == 'POST':
        hotel_name = hotel.name
        hotel.delete()
        messages.success(request, f'Hotel "{hotel_name}" has been deleted successfully.')
        return redirect('dashboard')
    
    return render(request, 'delete_hotel.html', {'hotel': hotel})
