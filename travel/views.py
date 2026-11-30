from django.shortcuts import redirect, render
from .forms import BookingForm


def home (request):
    return render(request,'travel/index.html')

def services (request):
    return render(request,'travel/services.html')

def packages(request):
    return render(request, 'travel/packages.html')


def destinations(request):
    return render(request, 'travel/destinations.html')


def about (request):
    return render(request,"travel/about.html")


def create_booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            return render(
                request,
                'travel/booking_success.html',
                {'booking': booking}
            )
        return render(
            request,
            'travel/index.html',
            {'form': form}
        )
    return redirect('home')



