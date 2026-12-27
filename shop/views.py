
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.db import transaction

from .models import (
    Category,
    Product,
    ProductVariant,
    Cart,
    CartItem,
    Order,
    OrderItem,
    WishlistItem,
)


# PRODUCT LIST

# PRODUCT LIST WITH SEARCH AND CATEGORY FILTER
def product_list(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()

    search_query = request.GET.get("search", "").strip()
    category_id = request.GET.get("category", "").strip()

    if search_query:
        products = products.filter(name__icontains=search_query)

    if category_id:
        products = products.filter(category_id=category_id)

    return render(
        request,
        "shop/product_list.html",
        {
            "products": products,
            "categories": categories,
            "search_query": search_query,
            "selected_category": category_id,
        }
    )



# PRODUCT DETAIL
def product_detail(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
        available=True
    )

    variants = ProductVariant.objects.filter(
        product=product
    ).order_by("size", "color")

    return render(
        request,
        "shop/product_detail.html",
        {
            "product": product,
            "variants": variants,
        }
    )


# ADD TO CART
def add_to_cart(request, product_id):
    if not request.user.is_authenticated:
        return redirect("login")

    if request.method != "POST":
        return redirect("product_detail", product_id=product_id)

    product = get_object_or_404(
        Product,
        id=product_id,
        available=True
    )

    variants_exist = ProductVariant.objects.filter(
        product=product
    ).exists()

    variant = None

    if variants_exist:
        variant_id = request.POST.get("variant")

        if not variant_id:
            return redirect("product_detail", product_id=product.id)

        variant = get_object_or_404(
            ProductVariant,
            id=variant_id,
            product=product
        )

        available_stock = variant.stock

    else:
        available_stock = product.stock

    if available_stock <= 0:
        return redirect("product_detail", product_id=product.id)

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        variant=variant,
        defaults={"quantity": 1}
    )

    if not created:
        if cart_item.quantity < available_stock:
            cart_item.quantity += 1
            cart_item.save()

    return redirect("cart")


# CART VIEW
def cart_view(request):
    if not request.user.is_authenticated:
        return redirect("login")

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    items = cart.items.select_related(
        "product",
        "variant"
    )

    total = sum(
        item.total_price()
        for item in items
    )

    return render(
        request,
        "shop/cart.html",
        {
            "cart": cart,
            "items": items,
            "total": total,
        }
    )


# REGISTER
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            return render(
                request,
                "shop/register.html",
                {"error": "Username and password are required."}
            )

        if User.objects.filter(username=username).exists():
            return render(
                request,
                "shop/register.html",
                {"error": "Username already exists."}
            )

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect("login")

    return render(request, "shop/register.html")


# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("product_list")

        return render(
            request,
            "shop/login.html",
            {"error": "Invalid username or password."}
        )

    return render(request, "shop/login.html")


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect("product_list")


# CHECKOUT
def checkout_view(request):
    if not request.user.is_authenticated:
        return redirect("login")

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    items = list(
        cart.items.select_related("product", "variant")
    )

    if not items:
        return redirect("cart")

    total = sum(
        item.total_price()
        for item in items
    )

    if request.method == "POST":
        shipping_address = request.POST.get(
            "shipping_address", ""
        ).strip()

        payment_method = request.POST.get(
            "payment_method", "COD"
        )

        if not shipping_address:
            return render(
                request,
                "shop/checkout.html",
                {
                    "items": items,
                    "total": total,
                    "error": "Please enter shipping address."
                }
            )

        if payment_method not in ["COD", "Razorpay", "Stripe"]:
            payment_method = "COD"

        # Check stock before creating the order
        for item in items:
            if item.variant:
                available_stock = item.variant.stock
            else:
                available_stock = item.product.stock

            if item.quantity > available_stock:
                return render(
                    request,
                    "shop/checkout.html",
                    {
                        "items": items,
                        "total": total,
                        "error": f"Insufficient stock for {item.product.name}."
                    }
                )

        # Create order and update stock together
        with transaction.atomic():
            order = Order.objects.create(
                user=request.user,
                shipping_address=shipping_address,
                payment_method=payment_method,
                total_amount=total
            )

            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    variant=item.variant,
                    quantity=item.quantity,
                    price=item.product.price
                )

                if item.variant:
                    item.variant.stock -= item.quantity
                    item.variant.save(update_fields=["stock"])
                else:
                    item.product.stock -= item.quantity
                    item.product.save(update_fields=["stock"])

            cart.items.all().delete()

        return redirect("order_history")

    return render(
        request,
        "shop/checkout.html",
        {
            "items": items,
            "total": total,
        }
    )


# ORDER HISTORY
def order_history(request):
    if not request.user.is_authenticated:
        return redirect("login")

    orders = request.user.orders.all().order_by("-created_at")

    return render(
        request,
        "shop/order_history.html",
        {"orders": orders}
    )


# ORDER DETAIL
def order_detail(request, order_id):
    if not request.user.is_authenticated:
        return redirect("login")

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    items = order.items.select_related(
        "product",
        "variant"
    )

    return render(
        request,
        "shop/order_detail.html",
        {
            "order": order,
            "items": items
        }
    )


# ADD TO WISHLIST
def add_to_wishlist(request, product_id):
    if not request.user.is_authenticated:
        return redirect("login")

    product = get_object_or_404(
        Product,
        id=product_id,
        available=True
    )

    WishlistItem.objects.get_or_create(
        user=request.user,
        product=product
    )

    return redirect("wishlist")


# WISHLIST VIEW
def wishlist_view(request):
    if not request.user.is_authenticated:
        return redirect("login")

    wishlist_items = WishlistItem.objects.filter(
        user=request.user
    ).select_related("product")

    return render(
        request,
        "shop/wishlist.html",
        {"wishlist_items": wishlist_items}
    )


# REMOVE FROM WISHLIST
def remove_from_wishlist(request, product_id):
    if not request.user.is_authenticated:
        return redirect("login")

    WishlistItem.objects.filter(
        user=request.user,
        product_id=product_id
    ).delete()

    return redirect("wishlist")
