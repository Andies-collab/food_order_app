from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages

from .models import Food,Order
from collections import defaultdict
from django.db.models import Q


def home(request):
    foods = Food.objects.all()

    # Get search query
    query = request.GET.get('q')
    filter_option = request.GET.get('filter')

    if query:
        foods = foods.filter(name__icontains=query)

    if filter_option == 'vegetarian':
        foods = foods.filter(is_vegetarian=True)
    elif filter_option == 'budget':
        foods = foods.filter(price__lte=5000)  # example: foods $5 or less

    # Categorize foods
    categorized = defaultdict(list)
    for food in foods:
        categorized[food.category].append(food)

    # Popular foods (top 5)
    popular_foods = foods[:5]

    return render(request, 'orders/home.html', {
        'foods': dict(categorized),
        'popular_foods': popular_foods,
    })



def place_order(request, food_id):
    food = get_object_or_404(Food, id=food_id)
    recent_orders = None
    success_message = None

    if request.method == "POST":
        name = request.POST.get("name")
        address = request.POST.get("address")
        # Save the order
        Order.objects.create(food=food, customer_name=name, address=address)
        success_message = f"Order for {food.name} placed successfully!"
        # Show recent orders for this customer
        recent_orders = Order.objects.filter(customer_name=name).order_by('-created_at')[:5]
    
    return render(request, "orders/place_order.html", {
        "food": food,
        "success_message": success_message,
        "recent_orders": recent_orders
    })
