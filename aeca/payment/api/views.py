import stripe
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect
from django.conf import settings
from django.urls import reverse
from rest_framework.views import APIView
from django.http import HttpResponse
from aeca.payment.models import Payment
from aeca.payment.api.serilaizer import paymentSerializer


stripe.api_key = settings.STRIPE_SECRET_KEY 
endpoint_secret = settings.STRIPE_WEBHOOK_SECRET


class createcheckoutsessionView(APIView):
    serializer_class = paymentSerializer

    def post(self, *args, **kwargs):
        host = self.request.get_host() 
        amount = 2000
        currency = "usd"
  
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[
                {
                    "price_data": {
                         'currency': 'usd',
                         'unit_amount': 100,
                         'product_data': {
                              'name': 'members',
                            #   'image': '',
                         },
                    },
                    'quantity': 1,
                },
            ],
            mode='payment',
            success_url="http://{}{}".format(host,reverse("payment:payment-success")),
            cancel_url="http://{}{}".format(host,reverse("payment:payment-cancel")),
        )

        payment = Payment.objects.create(
            amount=amount / 100,
            currency=currency,
            status="pending",
            stripe_payment_intent=checkout_session.payment_intent
        )
        print("checkout session URL:", checkout_session.url)
        return redirect(checkout_session.url, code=303)

def payment_success(request):
    context = {
        'payment_status': 'success'
    }
    return render(request, 'confirmation.html', context)
    
def payment_cancel(request):
    context = {
        'payment_status': 'cancel'
    }
    return render(request, 'confirmation.html', context)


@csrf_exempt
def my_webhook_view(request):
    if request.method != "POST":
        return HttpResponse("Invalid request method", status=405)
    
    payload = request.body
    sig_header = request.headers.get("Stripe-Signature")
    
    if not sig_header:
        return HttpResponse("Missing Stripe-Signature", status=400)

    try:
        event = stripe.Webhook.construct_event(
        payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
    )
    except ValueError:
    # Invalid payload
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError:
    # Invalid signature
        return HttpResponse(status=400)

    if event['type'] == 'checkout.session.completed':
        session = event["data"]["object"]

        if session.payment_status == "paid":
            fulfill_checkout(session)

    print(event)

    return HttpResponse(status=200)

def fulfill_checkout(session):
   print("fulfilling checkout for session:", session)
   paymnet_intent_id = session["payment_intent"]
   payment = Payment.objects.filter(stripe_payment_intent=paymnet_intent_id).first()

   if payment:
       payment.status = "completed"
       payment.save()