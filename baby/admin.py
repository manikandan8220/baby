# .......navbar..........


from django.contrib import admin
from .models import NavbarLogo, NavMenuItem, SearchLog

@admin.register(NavbarLogo)
class NavbarLogoAdmin(admin.ModelAdmin):
    list_display = ('id', 'alt_text', 'image')  

@admin.register(NavMenuItem)
class NavMenuItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'link') 
    search_fields = ('name',)
    ordering = ('id',) 

@admin.register(SearchLog)
class SearchLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'keyword', 'searched_at') 
    readonly_fields = ('searched_at',)
    ordering = ('-searched_at',)


#......... banner.......

from django.contrib import admin
from .models import BabyBanner

@admin.register(BabyBanner)
class BabyBannerAdmin(admin.ModelAdmin):
    list_display = ('title',)

#.......... product..........

from django.contrib import admin
from django.utils.html import format_html
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'title', 'order')
    list_editable = ('order',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="80" height="80" style="border-radius:10px;object-fit:cover;">', obj.image.url)
        return "No Image"
    image_preview.short_description = "Preview"

#.......... trust..........

from django.contrib import admin
from .models import TrustSection

@admin.register(TrustSection)
class TrustSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'order')
    list_editable = ('order',)
    list_per_page = 10



from django.contrib import admin
from .models import FeaturedItem

@admin.register(FeaturedItem)
class FeaturedItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'mrp', 'rating', 'is_new')


from django.contrib import admin
from .models import FeaturedCard

@admin.register(FeaturedCard)
class FeaturedCardAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'button_text')

from django.contrib import admin
from .models import RightImageCard

@admin.register(RightImageCard)
class RightImageCardAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'button_text')



from django.contrib import admin
from .models import PromoCard

@admin.register(PromoCard)
class PromoCardAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'button_text')


# container

from django.contrib import admin
from .models import ContainerSection
from django.utils.html import format_html

@admin.register(ContainerSection)
class ContainerSectionAdmin(admin.ModelAdmin):
    list_display = ('image_tag', 'name', 'subtitle', 'order')
    list_editable = ('order',)
    search_fields = ('name', 'subtitle')
    readonly_fields = ('image_tag',)
    ordering = ('order',)

    fieldsets = (
        (None, {
            'fields': ('image', 'image_tag', 'name', 'subtitle', 'order')
        }),
    )

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height: 50px;"/>', obj.image.url)
        return "-"
    image_tag.short_description = 'Image'



# faq

from django.contrib import admin
from .models import FAQ

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question',)
    search_fields = ('question',)



# footer

from django.contrib import admin
from .models import Footer

@admin.register(Footer)
class FooterAdmin(admin.ModelAdmin):
    list_display = ['id', 'copyright_text']
    fieldsets = (
        ('KNOW', {
            'fields': ('about_us', 'about_store', 'bulk_purchase')
        }),
        ('TERMS & CONDITIONS', {
            'fields': ('shipping_policy', 'privacy_policy', 'faqs')
        }),
        ('CONTACT US', {
            'fields': ('sale_email', 'call_number', 'complaint_number', 'chat_time', 'complaint_email')
        }),
        ('FOLLOW US', {
            'fields': ('instagram_link', 'facebook_link', 'twitter_link')
        }),
        ('COPYRIGHT', {
            'fields': ('copyright_text',)
        }),
    )




# ..................about........................

from django.contrib import admin
from .models import AboutSection

@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'order')
    list_editable = ('order',)
    search_fields = ('title', 'subtitle',)
    ordering = ('order',)


from django.contrib import admin
from .models import CenterTextSection

@admin.register(CenterTextSection)
class CenterTextSectionAdmin(admin.ModelAdmin):
    list_display = ("title",)
    fieldsets = (
        ("Main Title", {"fields": ("title",)}),
        ("Subtitles (Up to 5)", {"fields": ("subtitle1", "subtitle2", "subtitle3", "subtitle4", "subtitle5")}),
    )



# ..................offers........................
 
from django.contrib import admin
from .models import OffersCard

@admin.register(OffersCard)
class OffersCardAdmin(admin.ModelAdmin):
    list_display = ('name', 'label', 'mrp', 'selling_price')
    list_filter = ('label',)
    search_fields = ('name',)



# ..................contacts.......................

from django.contrib import admin
from .models import ContactInformation, ContactMessage

@admin.register(ContactInformation)
class ContactInformationAdmin(admin.ModelAdmin):
    list_display = ('phone_number', 'email', 'address')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone_number', 'subject', 'created_at')
    search_fields = ('first_name', 'email', 'subject')
    list_filter = ('subject', 'created_at')


# .............pampers............



from django.contrib import admin
from .models import ProductCard, BoyCard ,GirlCard,ShopCard,StrollerCard,BottleCard

@admin.register(ProductCard)
class ProductCardAdmin(admin.ModelAdmin):
    list_display = ('name', 'label', 'mrp', 'selling_price')
    list_filter = ('label',)
    search_fields = ('name',)

@admin.register(BoyCard)
class BoyCardAdmin(admin.ModelAdmin):
    list_display = ('name', 'label', 'mrp', 'selling_price')
    list_filter = ('label',)
    search_fields = ('name',)


@admin.register(GirlCard)
class GirlCardAdmin(admin.ModelAdmin):
    list_display = ('name', 'label', 'mrp', 'selling_price')
    list_filter = ('label',)
    search_fields = ('name',)

@admin.register(ShopCard)
class ShopCardAdmin(admin.ModelAdmin):
    list_display = ('name', 'label', 'mrp', 'selling_price')
    list_filter = ('label',)
    search_fields = ('name',)

@admin.register(StrollerCard)
class StrollerCardAdmin(admin.ModelAdmin):
    list_display = ('name', 'label', 'mrp', 'selling_price')
    list_filter = ('label',)
    search_fields = ('name',)

@admin.register(BottleCard)
class BottleCardAdmin(admin.ModelAdmin):
    list_display = ('name', 'label', 'mrp', 'selling_price')
    list_filter = ('label',)
    search_fields = ('name',)