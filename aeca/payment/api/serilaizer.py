from rest_framework import serializers
from aeca.payment.models import Payment


class paymentSerializer(serializers.ModelSerializer):
    payment_id = serializers.PrimaryKeyRelatedField(
        queryset=Payment.objects.all(), source='payment',
        write_only=True, many=True
    )
    class Meta:
        model = Payment
        fields = ['id', 'payment_id', 'stripe_customer_id', 'stripe_checkout_id', 'stripe_product_id', 'price', 'currency', 'has_paid']
        read_only_fields = ['id', 'slug']