from rest_framework import serializers
from aeca.members.models import membershipform

class membershipformSerializer(serializers.ModelSerializer):
    class Meta:
        model = membershipform
        fields = ['name', 'address', 'email', 'city', 'state','postcode', 'country', 'business_name', 'business_address', 'business_city', 
                  'membership_type', 'membership_number', 'business_state', 'business_postcode', 'business_country', 'work_phone', 'mobile_phone', 'year_established', 'abn',
                  'main_business_activity', 'reference_name', 'reference_business', 'reference_address', 'reference_city',
                  'reference_state', 'reference_postcode', 'reference_country', 'reference_mobile_phone', 'reference_work_phone']
                #   'registered_business', 'office_location', 'agreement_with_institutes', 'written_referrals']