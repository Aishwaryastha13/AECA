from django.urls import path
from aeca.members.api.views import registrationformAPIView
from aeca.payment.api.views import createcheckoutsessionView, my_webhook_view, payment_success, payment_cancel

app_name = "members"
app_name = "payment"

urlpatterns = [

    path("Registration-form-api/", registrationformAPIView.as_view(), name="reg-form_api"),
    path("create-checkout-session/", createcheckoutsessionView.as_view(), name="create-checkout-session"),
    path("payment-success/", payment_success, name='payment-success'), 
    path("payment-cancel/", payment_cancel, name="payment-cancel"),
    path("webhook/stripe/", my_webhook_view, name="stripe")
]