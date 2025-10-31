from django.db import models

class NavbarLogo(models.Model):
    image = models.ImageField(upload_to='logos/')
    alt_text = models.CharField(max_length=100)

    def __str__(self):
        return self.alt_text


class NavMenuItem(models.Model):
    name = models.CharField(max_length=50)
    link = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class SearchLog(models.Model):
    keyword = models.CharField(max_length=255)
    searched_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.keyword



from django.db import models
class BabyBanner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField()
    background_color = models.CharField(max_length=50, default="#dff6ff")
    rainbow_image = models.ImageField(upload_to='banner/', blank=True, null=True)
    baby_image = models.ImageField(upload_to='banner/', blank=True, null=True)

    def __str__(self):
        return self.title


from django.db import models
class Product(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='products/')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


from django.db import models
class TrustSection(models.Model):
    image = models.ImageField(upload_to='trust_sections/')
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300)
    order = models.PositiveIntegerField(default=0, help_text="Display order")

    class Meta:
        ordering = ['order']
        verbose_name = "Trust Section"
        verbose_name_plural = "Trust Sections"

    def __str__(self):
        return self.title


from django.db import models
class FeaturedItem(models.Model):
    title = models.CharField(max_length=100)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.IntegerField(default=5)
    image = models.ImageField(upload_to='featured_items/')
    is_new = models.BooleanField(default=True)

    def __str__(self):
        return self.title


from django.db import models
class FeaturedCard(models.Model):
    title = models.CharField(max_length=150)
    subtitle = models.CharField(max_length=250, blank=True)
    image = models.ImageField(upload_to='featured_cards/')
    button_text = models.CharField(max_length=50, default='Buy Now')
    button_link = models.URLField(blank=True)  

    def __str__(self):
        return self.title


from django.db import models
class RightImageCard(models.Model):
    """
    Admin-manageable card for homepage:
    - Right image
    - Left title, subtitle, button
    """
    title = models.CharField(max_length=150)
    subtitle = models.CharField(max_length=250, blank=True)
    image = models.ImageField(upload_to='right_image_cards/')
    button_text = models.CharField(max_length=50, default='Buy Now')
    button_link = models.URLField(blank=True)

    def __str__(self):
        return self.title





from django.db import models
class PromoCard(models.Model):
    """
    Admin-manageable card for homepage:
    - Left image
    - Right title, subtitle, button
    """
    title = models.CharField(max_length=150)
    subtitle = models.CharField(max_length=250, blank=True)
    image = models.ImageField(upload_to='promo_cards/')
    button_text = models.CharField(max_length=50, default='Buy Now')
    button_link = models.URLField(blank=True)

    def __str__(self):
        return self.title


# container


from django.db import models
class ContainerSection(models.Model):
    """
    Model for a single container in a section.
    """
    image = models.ImageField(upload_to='containers/')
    name = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=255)
    order = models.PositiveIntegerField(default=0, help_text="Order of display in section")

    class Meta:
        ordering = ['order']
        verbose_name = "Container"
        verbose_name_plural = "Containers"

    def __str__(self):
        return self.name



# Faq


from django.db import models
class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()

    def __str__(self):
        return self.question



# footer


from django.db import models
class Footer(models.Model):
    # KNOW section
    about_us = models.CharField(max_length=200, blank=True, null=True)
    about_store = models.CharField(max_length=200, blank=True, null=True)
    bulk_purchase = models.CharField(max_length=200, blank=True, null=True)

    # TERMS section
    shipping_policy = models.CharField(max_length=200, blank=True, null=True)
    privacy_policy = models.CharField(max_length=200, blank=True, null=True)
    faqs = models.CharField(max_length=200, blank=True, null=True)

    # CONTACT section
    sale_email = models.EmailField(blank=True, null=True)
    call_number = models.CharField(max_length=20, blank=True, null=True)
    complaint_number = models.CharField(max_length=20, blank=True, null=True)
    chat_time = models.CharField(max_length=200, blank=True, null=True)
    complaint_email = models.EmailField(blank=True, null=True)

    # FOLLOW US section
    instagram_link = models.URLField(blank=True, null=True)
    facebook_link = models.URLField(blank=True, null=True)
    twitter_link = models.URLField(blank=True, null=True)

    # Footer bottom
    copyright_text = models.CharField(max_length=200, default="© 2025 All Rights Reserved.")

    def __str__(self):
        return "Website Footer"


# ............... about  ................


from django.db import models
class AboutSection(models.Model):
    title = models.CharField(max_length=300)
    subtitle = models.CharField(max_length=1000, blank=True, null=True)
    image = models.ImageField(upload_to='about/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order")

    class Meta:
        ordering = ['order']
        verbose_name = "About Section"
        verbose_name_plural = "About Sections"

    def __str__(self):
        return self.title


from django.db import models

# 🔹 Center Title Section
class CenterTextSection(models.Model):
    title = models.CharField(max_length=200, help_text="Main Title (center big heading)")
    subtitle1 = models.CharField(max_length=200, help_text="Subtitle 1", blank=True, null=True)
    subtitle2 = models.CharField(max_length=200, help_text="Subtitle 2", blank=True, null=True)
    subtitle3 = models.CharField(max_length=200, help_text="Subtitle 3", blank=True, null=True)
    subtitle4 = models.CharField(max_length=200, help_text="Subtitle 4", blank=True, null=True)
    subtitle5 = models.CharField(max_length=200, help_text="Subtitle 5", blank=True, null=True)

    class Meta:
        verbose_name = "Center Text Section"
        verbose_name_plural = "Center Text Sections"

    def __str__(self):
        return self.title

# ..............   offers   ...............

from django.db import models

class OffersCard(models.Model):
    LABEL_CHOICES = [
        ('NEW', 'New'),
        ('HOT', 'Hot'),
        ('SALE', 'Sale'),
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='offers_cards/')
    label = models.CharField(max_length=10, choices=LABEL_CHOICES, default='NEW')
    rating = models.PositiveSmallIntegerField(default=5)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    button_text = models.CharField(max_length=20, default='Buy')

    class Meta:
        verbose_name = "Offers Card"
        verbose_name_plural = "Offers Cards"

    def __str__(self):
        return self.name



# ..............   contacts   ................


from django.db import models

class ContactInformation(models.Model):
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()

    def __str__(self):
        return self.email


class ContactMessage(models.Model):
    SUBJECT_CHOICES = [
        ('General Inquiry', 'General Inquiry'),
        ('Call Request', 'Call Request'),
        ('Complaint', 'Complaint'),
        ('Information', 'Information'),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    subject = models.CharField(max_length=50, choices=SUBJECT_CHOICES)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.subject}"


# ...............pampers...............



from django.db import models
# 🧷 Pampers Product Cards
class ProductCard(models.Model):
    LABEL_CHOICES = [
        ('NEW', 'New'),
        ('HOT', 'Hot'),
        ('SALE', 'Sale'),
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='product_cards/')
    label = models.CharField(max_length=10, choices=LABEL_CHOICES, default='NEW')
    rating = models.PositiveSmallIntegerField(default=5)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    button_text = models.CharField(max_length=20, default='Buy')

    class Meta:
        verbose_name = "Product Card"
        verbose_name_plural = "Product Cards"

    def __str__(self):
        return self.name


# 👦 Boy’s Fashion Product Cards


class BoyCard(models.Model):
    LABEL_CHOICES = [
        ('NEW', 'New'),
        ('HOT', 'Hot'),
        ('SALE', 'Sale'),
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='boy_cards/')
    label = models.CharField(max_length=10, choices=LABEL_CHOICES, default='NEW')
    rating = models.PositiveSmallIntegerField(default=5)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    button_text = models.CharField(max_length=20, default='Buy')

    class Meta:
        verbose_name = "Boy Card"
        verbose_name_plural = "Boy Cards"

    def __str__(self):
        return self.name



# 👦 girl’s Fashion Product Cards


class GirlCard(models.Model):
    LABEL_CHOICES = [
        ('NEW', 'New'),
        ('HOT', 'Hot'),
        ('SALE', 'Sale'),
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='girl_cards/')
    label = models.CharField(max_length=10, choices=LABEL_CHOICES, default='NEW')
    rating = models.PositiveSmallIntegerField(default=5)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    button_text = models.CharField(max_length=20, default='Buy')

    class Meta:
        verbose_name = "Girl Card"
        verbose_name_plural = "Girl Cards"

    def __str__(self):
        return self.name


# 👦 shop Fashion Product Cards


class ShopCard(models.Model):
    LABEL_CHOICES = [
        ('NEW', 'New'),
        ('HOT', 'Hot'),
        ('SALE', 'Sale'),
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='shop_cards/')
    label = models.CharField(max_length=10, choices=LABEL_CHOICES, default='NEW')
    rating = models.PositiveSmallIntegerField(default=5)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    button_text = models.CharField(max_length=20, default='Buy')

    class Meta:
        verbose_name = "Shop Card"
        verbose_name_plural = "Shop Cards"

    def __str__(self):
        return self.name


# 👦 stroller Fashion Product Cards


class StrollerCard(models.Model):
    LABEL_CHOICES = [
        ('NEW', 'New'),
        ('HOT', 'Hot'),
        ('SALE', 'Sale'),
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='stroller_cards/')
    label = models.CharField(max_length=10, choices=LABEL_CHOICES, default='NEW')
    rating = models.PositiveSmallIntegerField(default=5)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    button_text = models.CharField(max_length=20, default='Buy')

    class Meta:
        verbose_name = "Stroller Card"
        verbose_name_plural = "Stroller Cards"

    def __str__(self):
        return self.name


# 👦 bottle Fashion Product Cards


class BottleCard(models.Model):
    LABEL_CHOICES = [
        ('NEW', 'New'),
        ('HOT', 'Hot'),
        ('SALE', 'Sale'),
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='bottle_cards/')
    label = models.CharField(max_length=10, choices=LABEL_CHOICES, default='NEW')
    rating = models.PositiveSmallIntegerField(default=5)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2)
    button_text = models.CharField(max_length=20, default='Buy')

    class Meta:
        verbose_name = "Bottle Card"
        verbose_name_plural = "Bottle Cards"

    def __str__(self):
        return self.name


# .................card..............


from django.db import models

class CartItem(models.Model):
    product_name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='cart_images/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product_name} ({self.quantity})"

    def update_subtotal(self):
        self.subtotal = self.price * self.quantity
        self.save()



# .................razorpay....................



from django.db import models
from django.contrib.auth.models import User

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    razorpay_order_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_payment_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_signature = models.CharField(max_length=255, blank=True, null=True)
    amount = models.FloatField()
    status = models.CharField(max_length=50, default="Created")  
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - {self.user.username}"
