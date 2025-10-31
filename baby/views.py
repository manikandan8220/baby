# ............home............

from django.shortcuts import render
from .models import (
    NavbarLogo,
    NavMenuItem,
    SearchLog,
    BabyBanner,
    Product,
    TrustSection,
    FeaturedItem,
    FeaturedCard,
    PromoCard,
    RightImageCard,
    Footer,
    FAQ,
    ContainerSection,
)

def home_view(request):
    """
    Perfect Home Page View:
    ------------------------------------------------------
    Fetches all homepage data:
    - Navbar (Logo + Menu)
    - Search query logging
    - Main banner
    - Product previews (first 4)
    - Trust sections
    - Featured items & cards
    - Promo cards
    - Right image cards
    - Footer content
    - FAQs
    - 3 Containers (image, name, subtitle)
    - Static sections (Testimonials, FAQ titles)
    ------------------------------------------------------
    """

    # 🔹 Navbar data
    logo = NavbarLogo.objects.first()
    menus = NavMenuItem.objects.all()

    # 🔹 Search handling
    query = request.GET.get('search')
    if query:
        SearchLog.objects.create(keyword=query)

    # 🔹 Banner & Products
    banner = BabyBanner.objects.first()
    products = Product.objects.all()[:4]

    # 🔹 Trust Sections
    trust_sections = TrustSection.objects.all()

    # 🔹 Featured Items & Cards
    featured_items = FeaturedItem.objects.all()
    featured_cards = FeaturedCard.objects.all()
    promo_cards = PromoCard.objects.all()
    right_image_cards = RightImageCard.objects.all()

    # 🔹 Footer
    footer = Footer.objects.first()  

    # 🔹 FAQs
    faqs = FAQ.objects.all()

    # 🔹 Containers (first 3)
    containers = ContainerSection.objects.all()[:3]

    # 🔹 Static sections (can later move to admin model)
    static_sections = {
        "testimonials": {
            "title": "Customer Testimonials",
            "subtitle": "Parent favorites, baby approved",
        },
        "faq": {
            "title": "Frequently Asked Questions",
            "subtitle": "We're here to help – every step of the way",
        },
    }

    # 🔹 Context to pass to template
    context = {
        'logo': logo,
        'menus': menus,
        'banner': banner,
        'products': products,
        'trust_sections': trust_sections,
        'featured_items': featured_items,
        'featured_cards': featured_cards,
        'promo_cards': promo_cards,
        'right_image_cards': right_image_cards,
        'footer': footer,
        'faqs': faqs,
        'containers': containers,
        'static_sections': static_sections,
    }

    return render(request, 'baby/home.html', context)


# ............about............


from django.shortcuts import render
from .models import (
    NavbarLogo,
    NavMenuItem,
    Footer,
    AboutSection,
    CenterTextSection,
)

def about_view(request):
    """
    🔹 About Page View (Fully Dynamic)
    ---------------------------------------------
    Fetches:
      ✅ Navbar: Logo + Menu Items
      ✅ Footer: All footer content
      ✅ About Section: Title, Subtitle, Description, Image
      ✅ Center Text Section: One main title + 5 subtitles (all editable via admin)
    """

    # 🔹 Navbar data
    logo = NavbarLogo.objects.first()
    menus = NavMenuItem.objects.all()

    # 🔹 Footer data
    footer = Footer.objects.first()

    # 🔹 About Section (top part with image + text)
    about_sections = AboutSection.objects.all().order_by('order')

    # 🔹 Center Section (title + 5 subtitles)
    center_section = CenterTextSection.objects.first()

    # 🔹 Combine all context data
    context = {
        'logo': logo,
        'menus': menus,
        'footer': footer,
        'about_sections': about_sections,
        'center_section': center_section,
        'title': 'About Us',
    }

    return render(request, 'baby/about.html', context)


# ............offers............


from django.shortcuts import render
from .models import NavbarLogo, NavMenuItem, Footer, OffersCard

# 🔹 Common base context
def base_context(title):
    logo = NavbarLogo.objects.first()
    menus = NavMenuItem.objects.all()
    footer = Footer.objects.first()
    return {
        'logo': logo,
        'menus': menus,
        'footer': footer,
        'title': title,
    }

# 🎁 Offers Page View
def offers_view(request):
    """
    🎁 Offers Page View with Price Filtering
    -----------------------------------------------------
    - Displays all offers dynamically from OffersCard model.
    - Supports price filter options (100–1000, 1000–1500, above 1500).
    - Includes Navbar, Menu & Footer.
    """

    # Common header/footer
    context = base_context("Special Offers")

    # --- Filter Logic ---
    price_filter = request.GET.get('price')
    cards = OffersCard.objects.all()  

    if price_filter == "100-500":
        cards = cards.filter(selling_price__gte=100, selling_price__lte=500)
    elif price_filter == "500-1000":
        cards = cards.filter(selling_price__gte=500, selling_price__lte=1000)
    elif price_filter == "above-1000":
        cards = cards.filter(selling_price__gt=1000)

    # Add data to context
    context.update({
        'cards': cards,
        'selected_filter': price_filter,
    })

    return render(request, 'baby/offers.html', context)


# ............products............


from django.shortcuts import render
from .models import (
    NavbarLogo,
    NavMenuItem,
    Footer
)

def products_view(request):

      # 🔹 Navbar data
    logo = NavbarLogo.objects.first()
    menus = NavMenuItem.objects.all()

     # 🔹 Footer
    footer = Footer.objects.first()  

    base_context = {
        'logo': logo,
        'menus': menus,
        'footer': footer,
        'title': 'products',
       
    }
    return render(request, 'baby/products.html', base_context)



# ............contact............


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import NavbarLogo, NavMenuItem, Footer, ContactInformation, ContactMessage

def contact_view(request):
    """
    📞 Contact Page View
    - Shows contact info (from admin)
    - Handles form submit
    - Validates all fields
    - Saves message & redirects to Home
    """
    logo = NavbarLogo.objects.first()
    menus = NavMenuItem.objects.all()
    footer = Footer.objects.first()
    contact = ContactInformation.objects.first()

    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Validation
        if not all([first_name, last_name, email, phone_number, subject, message]):
            messages.error(request, "⚠️ Please fill all the required fields.")
        else:
            ContactMessage.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone_number=phone_number,
                subject=subject,
                message=message
            )
         
            return redirect('home')

    context = {
        'logo': logo,
        'menus': menus,
        'footer': footer,
        'contact': contact,
        'title': 'Contact Us',
    }
    return render(request, 'baby/contact.html', context)




# ...........product fasion items..............




from django.shortcuts import render
from .models import (
    NavbarLogo, NavMenuItem, Footer,
    ProductCard, BoyCard, GirlCard,
    ShopCard, StrollerCard, BottleCard
)

# 🔹 Common header/footer context
def base_context(title):
    logo = NavbarLogo.objects.first()
    menus = NavMenuItem.objects.all()
    footer = Footer.objects.first()
    return {'logo': logo, 'menus': menus, 'footer': footer, 'title': title}

# 🔹 Reusable filter function
def apply_price_filter(queryset, price_filter):
    if price_filter == "100-500":
        queryset = queryset.filter(selling_price__gte=100, selling_price__lte=500)
    elif price_filter == "500-1000":
        queryset = queryset.filter(selling_price__gte=500, selling_price__lte=1000)
    elif price_filter == "above-1000":
        queryset = queryset.filter(selling_price__gt=1000)
    return queryset


# 🎀 Pampers Page
def pampers_view(request):
    context = base_context("Pampers")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(ProductCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter})
    return render(request, 'baby/pampers.html', context)


# 👦 Boy’s Fashion
def boy_fashion_view(request):
    context = base_context("Boy’s Fashion")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(BoyCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter})
    return render(request, 'baby/boy_fashion.html', context)


# 👧 Girl’s Fashion
def girl_fashion_view(request):
    context = base_context("Girl’s Fashion")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(GirlCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter})
    return render(request, 'baby/girl_fashion.html', context)


# 🏪 Shop
def shop_view(request):
    context = base_context("Shop")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(ShopCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter})
    return render(request, 'baby/shop.html', context)


# 🚼 Stroller
def stroller_view(request):
    context = base_context("Stroller")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(StrollerCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter})
    return render(request, 'baby/stroller.html', context)


# 🍼 Bottle
def bottle_view(request):
    context = base_context("Bottle")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(BottleCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter})
    return render(request, 'baby/bottle.html', context)

# .................search..................


from django.shortcuts import render, redirect

def search_redirect_view(request):
    """
    🔍 Handles search box input and redirects to correct page.
    Example:
    - pampers -> /pampers/
    - boy, boys fashion -> /boys-fashion/
    - girl, girls fashion -> /girls-fashion/
    - shop -> /shop/
    - bottle -> /bottle/
    - stroller -> /stroller/
    """
    query = request.GET.get('q', '').strip().lower()

    # Map of search keywords → page name
    mapping = {
        'pampers': 'pampers',
        'boy': 'boy_fashion',
        'boys': 'boy_fashion',
        "boys fashion": 'boy_fashion',
        'girl': 'girl_fashion',
        'girls': 'girl_fashion',
        "girls fashion": 'girl_fashion',
        'shop': 'shop',
        'bottle': 'bottle',
        'stroller': 'stroller',
    }

    # find best match
    for key, view_name in mapping.items():
        if key in query:
            return redirect(view_name)

    # if no match, redirect home or show not found page
    return redirect('home')










#......... card.............



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import (
    NavbarLogo, NavMenuItem, Footer,
    ProductCard, BoyCard, GirlCard,
    ShopCard, StrollerCard, BottleCard,
    CartItem
)

# 🔹 Common Header/Footer Context
def base_context(title):
    logo = NavbarLogo.objects.first()
    menus = NavMenuItem.objects.all()
    footer = Footer.objects.first()
    return {'logo': logo, 'menus': menus, 'footer': footer, 'title': title}


# 🔹 Price Filter
def apply_price_filter(queryset, price_filter):
    if price_filter == "100-500":
        queryset = queryset.filter(selling_price__gte=100, selling_price__lte=500)
    elif price_filter == "500-1000":
        queryset = queryset.filter(selling_price__gte=500, selling_price__lte=1000)
    elif price_filter == "above-1000":
        queryset = queryset.filter(selling_price__gt=1000)
    return queryset


# 🔹 Category Page Views
def pampers_view(request):
    context = base_context("Pampers")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(ProductCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter, 'category': 'pampers'})
    return render(request, 'baby/pampers.html', context)

def boy_fashion_view(request):
    context = base_context("Boy Fashion")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(BoyCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter, 'category': 'boys'})
    return render(request, 'baby/boy_fashion.html', context)



def girl_fashion_view(request):
    context = base_context("Girl’s Fashion")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(GirlCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter, 'category': 'girls'})
    return render(request, 'baby/girl_fashion.html', context)

def shop_view(request):
    context = base_context("Shop")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(ShopCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter, 'category': 'shop'})
    return render(request, 'baby/shop.html', context)

def stroller_view(request):
    context = base_context("Stroller")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(StrollerCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter, 'category': 'stroller'})
    return render(request, 'baby/stroller.html', context)

def bottle_view(request):
    context = base_context("Bottle")
    price_filter = request.GET.get('price')
    cards = apply_price_filter(BottleCard.objects.all(), price_filter)
    context.update({'cards': cards, 'selected_filter': price_filter, 'category': 'bottle'})
    return render(request, 'baby/bottle.html', context)


# 🧠 Get product from any category model
def get_product_from_all_models(product_id):
    for model in [ProductCard, BoyCard, GirlCard, ShopCard, StrollerCard, BottleCard]:
        try:
            return model.objects.get(id=product_id)
        except model.DoesNotExist:
            continue
    return None


# 🛒 Add to Cart
def add_to_cart(request, product_id):
    product = get_product_from_all_models(product_id)
    if not product:
        messages.error(request, "Product not found.")
        return redirect(request.META.get('HTTP_REFERER', '/'))

    existing_item = CartItem.objects.filter(product_name=product.name).first()
    if existing_item:
        existing_item.quantity += 1
        existing_item.update_subtotal()
    else:
        CartItem.objects.create(
            product_name=product.name,
            image=product.image,
            price=product.selling_price,
            quantity=1,
            subtotal=product.selling_price,
        )

    messages.success(request, f"{product.name} added to cart!")
    return redirect('cart')


# ⚡ Buy Now
def buy_now(request, product_id):
    product = get_product_from_all_models(product_id)
    if not product:
        messages.error(request, "Product not found.")
        return redirect(request.META.get('HTTP_REFERER', '/'))

    CartItem.objects.all().delete()
    CartItem.objects.create(
        product_name=product.name,
        image=product.image,
        price=product.selling_price,
        quantity=1,
        subtotal=product.selling_price,
    )

    messages.success(request, f"You’re buying {product.name}!")
    return redirect('cart')


# 🛍️ Cart Page
def cart_view(request):
    context = base_context("Your Cart")
    items = CartItem.objects.all()

    subtotal = sum(item.subtotal for item in items)
    discount = 250 if subtotal > 1000 else 0
    shipping = 0
    total = subtotal - discount + shipping

    context.update({
        'items': items,
        'subtotal': subtotal,
        'discount': discount,
        'shipping': shipping,
        'total': total,
    })
    return render(request, 'baby/cart.html', context)


# ❌ Delete Cart Item
def delete_cart_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    messages.success(request, f"{item.product_name} removed from cart!")
    return redirect('cart')



# ...........................razorpay..........................










from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
import razorpay
from .models import NavbarLogo, NavMenuItem, Footer, Order


# 🔹 Common Header/Footer Context Helper
def base_context(title):
    logo = NavbarLogo.objects.first()
    menus = NavMenuItem.objects.all()
    footer = Footer.objects.first()
    return {'logo': logo, 'menus': menus, 'footer': footer, 'title': title}


@login_required
def checkout_view(request):
    # 🛒 Try to get amount from URL if coming from "Proceed to Checkout"
    amount_from_query = request.GET.get('amount')
    cart = request.session.get('cart', {})

    # 🔹 Case 1: No cart and no amount
    if not cart and not amount_from_query:
        messages.warning(request, "Your cart is empty.")
        return redirect('cart')

    # 🔹 Case 2: Use total from query if passed (ensures match with Cart page)
    if amount_from_query:
        try:
            total_amount = float(amount_from_query)
        except ValueError:
            messages.error(request, "Invalid total amount.")
            return redirect('cart')
    else:
        # 🔹 Case 3: Calculate total from session cart
        total_amount = sum(float(item['price']) * int(item['quantity']) for item in cart.values())

    # ✅ Convert to paise for Razorpay
    amount_paise = int(total_amount * 100)

    # ✅ Create Razorpay order
    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    payment = client.order.create({
        "amount": amount_paise,
        "currency": "INR",
        "payment_capture": "1"
    })

    # ✅ Save to database
    order = Order.objects.create(
        user=request.user,
        amount=total_amount,
        razorpay_order_id=payment['id']
    )

    # ✅ Send context to template
    context = {
        **base_context("Checkout"),
        'order': order,
        'razorpay_key': settings.RAZORPAY_KEY_ID,
        'amount': total_amount,  # 🔥 Same as Cart Total
        'payment': payment
    }
    return render(request, 'baby/checkout.html', context)



# 💰 Payment Success Callback
@csrf_exempt
def payment_success_view(request):
    order_id = request.GET.get('order_id')
    payment_id = request.GET.get('payment_id')
    signature = request.GET.get('signature')

    try:
        order = Order.objects.get(id=order_id)
        order.razorpay_payment_id = payment_id
        order.razorpay_signature = signature
        order.status = "Paid"
        order.save()

        # ✅ Clear session cart after payment success
        if 'cart' in request.session:
            del request.session['cart']

        context = {
            **base_context("Payment Success"),
            'order': order
        }
        return render(request, 'baby/payment_success.html', context)

    except Order.DoesNotExist:
        return JsonResponse({'error': 'Order not found'}, status=404)
