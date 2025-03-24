from django.db import models
from aeca.core.models import BaseModelWithSlug
from aeca.members.models import membershipform

# class Payment(BaseModelWithSlug):
    # STATUS_CHOICES = [
    #     ('pending', 'Pending'),
    #     ('completed', 'Completed'),
    #     ('failed', 'Failed'),
    # ]
    # name = models.ForeignKey(MembersDetails, on_delete=models.CASCADE)
    # has_paid = models.BooleanField(default=False)
    # amount = models.IntegerField()
    # currency = models.CharField(max_length=10, default='USD')
    # status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    # stripe_payment_intent = models.CharField(max_length=255, blank=True, null=True)
    # created_at = models.DateTimeField(auto_now=True)
    # updated_at = models.DateTimeField(auto_now=True)
    # is_archived = models.BooleanField(default=False)

    # def __str__(self):
    #     return f"Payment {self.id} - {self.status}"
    
    
    # name = models.ForeignKey(MembersDetails, on_delete=models.CASCADE, null=True, blank=True)
class Payment(BaseModelWithSlug):
    payment_id = models.CharField(max_length=100, blank=True)
    stripe_customer_id = models.CharField(max_length=500, blank=True)
    stripe_checkout_id = models.CharField(max_length=500, blank=True)
    stripe_product_id = models.CharField(max_length=500, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    currency = models.CharField(max_length=3, blank=True)
    has_paid = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.stripe_product_id} - Paid: {self.has_paid}"