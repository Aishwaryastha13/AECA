from django.db import models
from django.core.exceptions import ValidationError
from aeca.core.models import BaseModelWithSlug
from aeca.core.utils import generate_slug

class membershipform(BaseModelWithSlug):
    # Member Details
    name = models.CharField(max_length=50, null=True, blank=True)
    address = models.CharField(max_length=100)
    email = models.EmailField(max_length=50, unique=True)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    postcode = models.IntegerField()
    country = models.CharField(max_length=50, default='Australia')
    date_joined = models.DateTimeField(auto_now_add=True)
    signature = models.ImageField(upload_to='signature/', blank=False, null=False)
    approved_by = models.CharField(max_length=50, null=True, blank=True)
    checked_by = models.CharField(max_length=50, null=True, blank=True)

    # Membership Type
    YEARLY = 'yearly'
    LIFETIME = 'lifetime'
    RENEWAL = 'renewal'

    MEMBERSHIP_CHOICES = [
        (YEARLY, 'Yearly Membership'),
        (LIFETIME, 'Lifetime Membership'),
        (RENEWAL, 'Renewal Membership'),
    ]

    membership_type = models.CharField(max_length=20, choices=MEMBERSHIP_CHOICES, default=YEARLY)
    membership_number = models.IntegerField(unique=True)

    # Business Details
    business_name = models.CharField(max_length=100, null=True, blank=True)
    business_address = models.CharField(max_length=100, null=True, blank=True)
    business_city = models.CharField(max_length=50, null=True, blank=True)
    business_state = models.CharField(max_length=50, null=True, blank=True)
    business_postcode = models.IntegerField(null=True, blank=True)
    business_country = models.CharField(max_length=50, default='Australia')
    work_phone = models.CharField(max_length=20, null=True, blank=True)
    mobile_phone = models.CharField(max_length=20, null=True, blank=True)
    abn = models.CharField(max_length=20, null=True, blank=True)
    year_established = models.PositiveIntegerField(null=True, blank=True)
    main_business_activity = models.CharField(max_length=200, null=True, blank=True)

    # Reference Details
    reference_name = models.CharField(max_length=50, null=True, blank=True)
    reference_business = models.CharField(max_length=50, null=True, blank=True)
    reference_address = models.CharField(max_length=100, null=True, blank=True)
    reference_city = models.CharField(max_length=50, null=True, blank=True)
    reference_state = models.CharField(max_length=50, null=True, blank=True)
    reference_postcode = models.IntegerField(null=True, blank=True)
    reference_country = models.CharField(max_length=50, default='Australia')
    reference_work_phone = models.CharField(max_length=20, null=True, blank=True)
    reference_mobile_phone = models.CharField(max_length=20, null=True, blank=True)

    # Office Use
    position_held = models.CharField(max_length=50, null=True, blank=True)
    aeca_receipt_no = models.CharField(max_length=50, null=True, blank=True)
    fee_collected = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    office_date_recorded = models.DateTimeField(auto_now_add=True)

    # Membership Criteria Checklist
    registered_business = models.BooleanField(default=False)
    office_location = models.BooleanField(default=False)
    agreement_with_institutes = models.BooleanField(default=False)
    written_referrals = models.BooleanField(default=False)
    
    slug = models.SlugField(max_length=100, unique=True, blank=True)

    def clean(self):
        if self.membership_type not in [self.YEARLY, self.LIFETIME, self.RENEWAL]:
            raise ValidationError("Invalid membership type selected.")


    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_slug(f"{self.name}-{self.membership_number}")
        super().save(*args, **kwargs)

    # @property
    # def member_name(self):
    #     return f"{self.first_name} {self.last_name}".strip()

    def __str__(self):
        return f"{self.member_name} ({self.get_membership_type_display()})"
