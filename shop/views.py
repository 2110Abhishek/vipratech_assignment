from django.shortcuts import render, get_object_or_404
from django.shortcuts import get_object_or_404, redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from .models import Product, Order
import json
import stripe

stripe.api_key = settings.STRIPE_SECRET_KEY

def shop_view(request):
    products = Product.objects.all()
    orders = Order.objects.all().order_by('-created_at')
    return render(request, "shop/index.html", {
        "products": products,
        "orders": orders,
        "stripe_public_key": settings.STRIPE_PUBLIC_KEY
    })

@csrf_exempt
def create_checkout_session(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid request method"}, status=400)

    data = json.loads(request.body)
    product_id = data.get("product_id")
    quantity = int(data.get("quantity", 1))

    product = get_object_or_404(Product, id=product_id)

    try:
        session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=[{
                "price_data": {
                    "currency": "usd",
                    "product_data": {"name": product.name},
                    "unit_amount": int(product.price * 100),  # convert to cents
                },
                "quantity": quantity,
            }],
            mode="payment",
            success_url="http://127.0.0.1:8000/success/",
            cancel_url="http://127.0.0.1:8000/cancel/",
        )
        return JsonResponse({"url": session.url})
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@csrf_exempt
def delete_order(request, order_id):
    if request.method == "POST":
        order = get_object_or_404(Order, id=order_id)
        order.delete()
        return JsonResponse({"success": True})
    return JsonResponse({"error": "Invalid request"}, status=400)

def payment_success(request):
    return HttpResponse("<h2>Payment successful!</h2><a href='/'>Back to shop</a>")

def payment_cancel(request):
    return HttpResponse("<h2>Payment canceled.</h2><a href='/'>Back to shop</a>")
