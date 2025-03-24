from django.contrib import admin
from aeca.payment.models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ( 'payment_id', 'stripe_customer_id', 'stripe_checkout_id', 'stripe_product_id', 'price', 'currency', 'has_paid')
    search_fields = ('payment_id', 'has_paid', 'stripe_customer_id')
    list_filter = ('payment_id', 'has_paid', 'stripe_customer_id')

    # list_display = ('id', 'has_paid', 'stripe_payment_intent', 'amount', 'currency', 'status', 'created_at', 'updated_at')
    # search_fields = ('status', 'created_at')
    # list_filter = ('id', 'status', 'updated_at')
