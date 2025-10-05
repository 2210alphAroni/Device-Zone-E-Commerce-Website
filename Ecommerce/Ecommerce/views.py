from django.http import HttpResponse, HttpRequest,JsonResponse, HttpResponseBadRequest
from django.views import View
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.db.models import Q
import decimal
from django.views.decorators.http import require_POST
import json
from django.views.decorators.csrf import csrf_exempt
from decimal import Decimal
from django.urls import reverse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout as auth_logout
from django.contrib.auth import views as auth_views

# import models
from header.models import Allinfo
from footer.models import Info
from home.models import Slideimg,Homeinfo
from about.models import Introinfo,Team,Testimonial,Timeline
from contact.models import Forminfo,Contactcard,Form
from smartphone.models import Smartphoneinfo
from order.models import Order
from accessories.models import Accessoriesinfo
from accounts.models import Profile
from arrival.models import Arrivalinfo
from offer.models import Offerinfo


@login_required
def profile_view(request):
    profile = Profile.objects.get(user=request.user)
    return render(request, 'profile.html', {'profile': profile})


def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register')

        # Create the user
        user = User.objects.create_user(
            username=username,
            password=password1,
            email=email,
            first_name=name
        )

        # Create the profile
        Profile.objects.create(
            user=user,
            address=address,
            phone=phone
        )

        messages.success(request, "Registration successful! Please login.")
        return redirect('login')

    return render(request, 'register.html')

def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            # use an alias for Django's login
            from django.contrib.auth import login as auth_login
            auth_login(request, user)  # ✅ no conflict
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('/')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'login.html')


def logout(request):
    from django.contrib.auth import logout as auth_logout
    auth_logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('login')


def delete_account(request):
    if request.method == "POST":
        user = request.user

        # First, logout the user
        auth_logout(request)

        # Delete Profile (optional if using on_delete=models.CASCADE)
        Profile.objects.filter(user=user).delete()

        # Delete the User
        user.delete()

        messages.success(request, "Your account has been deleted successfully.")
        return redirect('login')

    return render(request, 'delete_account.html')




def home(request):
    # for header , footer & home
    all=Allinfo.objects.first()
    info=Info.objects.first()
    home=Homeinfo.objects.first()
    slide=Slideimg.objects.all()
    data={
        'all':all,
        'info':info,
        'home':home,
        'slide':slide,
    }
    return  render(request, "index.html",data)


def about(request):
    # for header , footer & about
    all=Allinfo.objects.first()
    info=Info.objects.first()
    intro=Introinfo.objects.first()
    timeline=Timeline.objects.all()
    team=Team.objects.all()
    testimonial=Testimonial.objects.all()
    data={
        'all':all,
        'info':info,
        'intro':intro,
        'timeline':timeline,
        'team':team,
        'testimonial':testimonial,
    }
    return render(request, "about.html",data)


def global_search(request):
    all=Allinfo.objects.first()
    info=Info.objects.first()

    query = request.GET.get("q", "")
    smartphones = Smartphoneinfo.objects.filter(
        Q(name__icontains=query) | Q(title__icontains=query)|
            Q(size__icontains=query) |
            Q(option__icontains=query)
    )
    accessories = Accessoriesinfo.objects.filter(
        Q(title__icontains=query) | Q(compat__icontains=query)
    )

    arrival = Arrivalinfo.objects.filter(
        Q(title__icontains=query) | Q(compat__icontains=query)
    )


    return render(request, "search_results.html", {
        'all':all,
        'info':info,
        "query": query,
        "smartphones": smartphones,
        "accessories": accessories,
        'arrival':arrival,
    })



@login_required
def smartphone(request):
    # for header , footer & smartphone
    all=Allinfo.objects.first()
    info=Info.objects.first()

    # search quary 
    query = request.GET.get('q', '')

    if query:
        smartphones = Smartphoneinfo.objects.filter(
            Q(name__icontains=query) |
            Q(title__icontains=query) |
            Q(size__icontains=query) |
            Q(option__icontains=query)
        )
    else:
        smartphones=Smartphoneinfo.objects.all()
    data={
        'all':all,
        'info':info,
        'query':query,
        'smartphones': smartphones,
    }
    return render (request, "smartphone.html",data)

@login_required
def accessories(request):
    # for header , footer & accessories
    all=Allinfo.objects.first()
    info=Info.objects.first()

    # search quary 
    query = request.GET.get('q', '')

    if query:
        accessories = Accessoriesinfo.objects.filter(
            Q(title__icontains=query) |
            Q(compat__icontains=query) 
        )
    else:
        accessories=Accessoriesinfo.objects.all()
    data={
        'all':all,
        'info':info,
        'query':query,
        'accessories':accessories,
    }
    return render(request, "accessories.html",data)


@login_required
def newarrival(request):
    # for header , footer & arrivalnewphone
    all=Allinfo.objects.first()
    info=Info.objects.first()

    # search quary 
    query = request.GET.get('q', '')

    if query:
        arrival=Arrivalinfo.objects.filter(
            Q(title__icontains=query) |
            Q(compat__icontains=query) 
        )
    else:
        arrival=Arrivalinfo.objects.all()
    data={
        'all':all,
        'info':info,
        'query':query,
        'arrival':arrival,
    }
    return render(request, "newarrival.html",data)


@login_required
def offers(request):
   # for header , footer & offers
    all=Allinfo.objects.first()
    info=Info.objects.first()
    offer=Offerinfo.objects.all()
    data={
        'all':all,
        'info':info,
        'offer':offer,
    }
    return render(request, "offers.html",data)


def contact(request):
    # for header , footer & contact
    all=Allinfo.objects.first()
    info=Info.objects.first()
    forminfo=Forminfo.objects.first()
    contactcard=Contactcard.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Save in database
        Form.objects.create(
            name=name,
            email=email,
            message=message
        )

        messages.success(request, 'Your message has been sent successfully!')
        return redirect('home')
    
    data={
        'all':all,
        'info':info,
        'forminfo':forminfo,
        'contactcard':contactcard,
    }

    return render(request, "contact.html",data)


# for add to cart

def cart_view(request):
    return render(request, 'smartphone/cart.html')

def cart(request):
    # for header , footer & cart
    all=Allinfo.objects.first()
    info=Info.objects.first()
    data={
        'all':all,
        'info':info,
    }
    return render(request, "cart.html",data)


@login_required
def payment(request):
    all = Allinfo.objects.first()
    info = Info.objects.first()

    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        cart_data = request.POST.get("cart_data")

        # Validate cart data
        if not cart_data:
            messages.error(request, "Your cart is empty! Please add items to pay.")
            return redirect("smartphone")  # redirect to smartphone page

        try:
            cart_list = json.loads(cart_data)
        except Exception:
            messages.error(request, "Invalid cart data.")
            return redirect("smartphone")

        if not cart_list:
            messages.error(request, "Your cart is empty! Please add items to pay.")
            return redirect("smartphone")

        # Calculate total amount
        total_amount = sum(Decimal(item['price']) * item['quantity'] for item in cart_list)

        # Save order to DB
        order = Order.objects.create(
            name=name,
            phone=phone,
            address=address,
            cart_data=cart_data,
            total_amount=total_amount
        )

        messages.success(request, f"Payment successful! Your order #{order.id} has been placed.")
        # Clear session cart if you want
        request.session["cart"] = []
        return redirect("home")

    # GET request
    cart = request.session.get("cart", [])
    data = {
        "all": all,
        "info": info,
        "cart": cart,
    }
    return render(request, "payment.html", data)



@csrf_exempt   # (or better use proper csrf with fetch)
def save_cart(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        cart = data.get("cart", [])
        request.session["cart"] = cart  # save to session
        return JsonResponse({"status": "ok"})
    return JsonResponse({"status": "error"}, status=400)


def faq(request):
    # for header , footer 
    all=Allinfo.objects.first()
    info=Info.objects.first()
    data={
        'all':all,
        'info':info,
    }
    return render(request, "faq.html",data)


def returns(request):
    # for header , footer 
    all=Allinfo.objects.first()
    info=Info.objects.first()
    data={
        'all':all,
        'info':info,
    }
    return render(request, "return.html",data)


def PrivacyPolicy(request):
    # for header , footer 
    all=Allinfo.objects.first()
    info=Info.objects.first()
    data={
        'all':all,
        'info':info,
    }
    return render(request, "PrivacyPolicy.html",data)