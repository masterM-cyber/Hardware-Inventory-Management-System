from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Product, Sale, Invoice
from django.db.models import Q
from .forms import ProductForm, SaleForm, SaleFormSet, AddStockForm
from django.db.models import F, Sum
from django import forms
from django.db import transaction
from django.db.models.deletion import ProtectedError
from django.utils import timezone
from datetime import date

def login_page(request):

    if request.method == 'POST':

        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        return render(request, 'hims/Login.html', {
            'error': 'Invalid email or password'
        })

    return render(request, 'hims/Login.html')

def register_page(request):

    if request.method == 'POST':

        store_name = request.POST.get('store_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not store_name or not email or not password:
            return render(request, 'hims/register.html', {
                'error': 'All fields are required'
            })

        if password != confirm_password:
            return render(request, 'hims/register.html', {
                'error': 'Passwords do not match'
            })

        if User.objects.filter(username=email).exists():
            return render(request, 'hims/register.html', {
                'error': 'Email already registered'
            })

        try:
            validate_password(password)
        except ValidationError as e:
            return render(request, 'hims/register.html', {
                'error': ' '.join(e.messages)
            })

        User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=store_name
        )

        return redirect('login')

    return render(request, 'hims/register.html')

@login_required(login_url='login')
def dashboard_page(request):

    products = Product.objects.filter(
        owner=request.user
    )

    sales = Sale.objects.filter(
        invoice__owner=request.user
    )

    total_products = products.count()

    low_stock_count = products.filter(
        quantity__lte=F('minimum_stock')
    ).count()

    total_revenue = sales.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    total_profit = sales.aggregate(
        total=Sum('profit')
    )['total'] or 0

    context = {
        'total_products': total_products,
        'low_stock_count': low_stock_count,
        'total_revenue': total_revenue,
        'total_profit': total_profit,
    }

    return render(
        request,
        'hims/dashboard.html',
        context
    )



@require_POST
def logout_page(request):
    logout(request)
    return redirect('login')
@login_required(login_url='login')
def stock_page(request):

    search = request.GET.get('search', '')

    products = Product.objects.filter(
    owner=request.user
).order_by('name')

    if search:
        products = products.filter(
            Q(name__icontains=search) |
            Q(category__icontains=search)
        )

    return render(request, 'hims/stock.html', {
        'products': products,
        'search': search
    })
@login_required(login_url='login')
def add_product(request):

    if request.method == 'POST':

        form = ProductForm(
            request.POST,
            user=request.user
        )

        if form.is_valid():

            product = form.save(commit=False)
            product.owner = request.user
            product.save()

            return redirect('stock')

    else:

        form = ProductForm(user=request.user)

    return render(request, 'hims/add_product.html', {
        'form': form
    })
@login_required(login_url='login')
def edit_product(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id,
        owner=request.user
    )

    if request.method == 'POST':

        form = ProductForm(
            request.POST,
            instance=product,
            user=request.user
        )

        if form.is_valid():

            form.save()
            return redirect('stock')

    else:

        form = ProductForm(
            instance=product,
            user=request.user
        )

    return render(request, 'hims/edit_product.html', {
        'form': form,
        'product': product
    })

@login_required(login_url='login')
def add_stock(request, product_id):

    product = get_object_or_404(
    Product,
    id=product_id,
    owner=request.user
)

    if request.method == 'POST':
        form = AddStockForm(request.POST)

        if form.is_valid():
            Product.objects.filter(
    id=product_id,
    owner=request.user
).update(
                quantity=F('quantity') + form.cleaned_data['quantity']
            )
            return redirect('stock')

    else:
        form = AddStockForm()

    return render(request, 'hims/add_stock.html', {
        'product': product,
        'form': form
    })
from django.shortcuts import get_object_or_404

@login_required(login_url='login')
def delete_product(request, pk):

    product = get_object_or_404(
    Product,
    pk=pk,
    owner=request.user
)

    error = None

    if request.method == 'POST':

        try:

            product.delete()

            return redirect('stock')

        except ProtectedError:

            error = (
                'This product cannot be deleted because '
                'it is associated with previous sales.'
            )

    return render(request, 'hims/delete_product.html', {
        'product': product,
        'error': error
    })
from django.db.models import F

@login_required(login_url='login')
def low_stock_page(request):

    products = Product.objects.filter(
        owner=request.user,
        quantity__lte=F('minimum_stock')
    ).order_by('quantity')

    return render(request, 'hims/lowStock.html', {
        'products': products,
        'total_low_stock': products.count()
    })
@login_required(login_url='login')
def billing_page(request):

    error = None

    if request.method == 'POST':

        formset = SaleFormSet(
            request.POST,
            form_kwargs={'user': request.user}
        )

        if formset.is_valid():

            try:

                with transaction.atomic():

                    invoice = Invoice.objects.create(
                        owner=request.user
                    )

                    grand_total = 0

                    for form in formset:

                        if not form.cleaned_data:
                            continue

                        product = form.cleaned_data['product']
                        quantity = form.cleaned_data['quantity']

                        updated = Product.objects.filter(
                            pk=product.pk,
                            owner=request.user,
                            quantity__gte=quantity
                        ).update(
                            quantity=F('quantity') - quantity
                        )

                        if updated == 0:

                            raise ValidationError(
                                f'Insufficient stock for {product.name}.'
                            )

                        product.refresh_from_db()

                        total_amount = (
                            product.selling_price * quantity
                        )

                        profit = (
                            product.selling_price -
                            product.purchase_price
                        ) * quantity

                        Sale.objects.create(
                            invoice=invoice,
                            product=product,
                            quantity=quantity,
                            selling_price=product.selling_price,
                            purchase_price=product.purchase_price,
                            total_amount=total_amount,
                            profit=profit
                        )

                        grand_total += total_amount

                    invoice.total_amount = grand_total

                    invoice.save(
                        update_fields=['total_amount']
                    )

                return redirect(
                    'invoice',
                    sale_id=invoice.id
                )

            except ValidationError as e:

                error = ' '.join(e.messages)

    else:

        formset = SaleFormSet(
            form_kwargs={'user': request.user}
        )

    products = Product.objects.filter(
        owner=request.user,
        quantity__gt=0
    )

    product_data = {
        str(product.id): {
            'price': str(product.selling_price),
            'stock': product.quantity
        }
        for product in products
    }

    return render(request, 'hims/billing.html', {
        'formset': formset,
        'product_data': product_data,
        'error': error
    })
@login_required(login_url='login')
def invoice_page(request, sale_id):
    invoice = get_object_or_404(
    Invoice,
    id=sale_id,
    owner=request.user
)
    items = invoice.items.select_related('product').all()

    return render(request, 'hims/invoice.html', {
        'invoice': invoice,
        'items': items
    })
@login_required(login_url='login')
def invoice_history(request):

    search = request.GET.get('search', '').strip()
    from_date = request.GET.get('from_date', '')
    to_date = request.GET.get('to_date', '')

    invoices = Invoice.objects.filter(
    owner=request.user
).prefetch_related(
    'items__product'
).order_by('-created_at')

    if search:

        condition = Q(
            items__product__name__icontains=search
        )

        if search.isascii() and search.isdecimal() and len(search) <= 18:
            condition |= Q(id=int(search))

        invoices = invoices.filter(condition).distinct()

    try:

        start = date.fromisoformat(from_date) if from_date else None
        end = date.fromisoformat(to_date) if to_date else None

        if start and end and start > end:
            raise ValueError(
                'From Date cannot be after To Date.'
            )

        if start:
            invoices = invoices.filter(
                created_at__date__gte=start
            )

        if end:
            invoices = invoices.filter(
                created_at__date__lte=end
            )

    except (ValidationError, ValueError):

        return render(request, 'hims/invoice_history.html', {
            'invoices': Invoice.objects.none(),
            'error': 'Please enter a valid date range.',
            'search': search,
            'from_date': from_date,
            'to_date': to_date
        })

    return render(request, 'hims/invoice_history.html', {
        'invoices': invoices,
        'search': search,
        'from_date': from_date,
        'to_date': to_date
    })
@login_required(login_url='login')
def profit_page(request):

    period = request.GET.get('period', 'all')
    from_date = request.GET.get('from_date', '')
    to_date = request.GET.get('to_date', '')

    today = timezone.localdate()

    error = None

    if period == 'today':

        from_date = today.isoformat()
        to_date = today.isoformat()

    elif period == 'month':

        from_date = today.replace(day=1).isoformat()
        to_date = today.isoformat()

    elif period == 'all':

        from_date = ''
        to_date = ''

    invoices = Invoice.objects.filter(
    owner=request.user
)

    try:

        start = date.fromisoformat(from_date) if from_date else None
        end = date.fromisoformat(to_date) if to_date else None

        if start and end and start > end:

            raise ValueError(
                'From Date cannot be after To Date.'
            )

        if start:

            invoices = invoices.filter(
                created_at__date__gte=start
            )

        if end:

            invoices = invoices.filter(
                created_at__date__lte=end
            )

    except ValueError:

        error = 'Please enter a valid date range.'
        invoices = Invoice.objects.none()

    sales = Sale.objects.filter(
        invoice__in=invoices
    )

    total_revenue = sales.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    total_cost = sales.aggregate(
        total=Sum(F('purchase_price') * F('quantity'))
    )['total'] or 0

    total_profit = sales.aggregate(
        total=Sum('profit')
    )['total'] or 0

    total_sales = invoices.count()

    total_units = sales.aggregate(
        total=Sum('quantity')
    )['total'] or 0

    return render(request, 'hims/profit.html', {
        'total_revenue': total_revenue,
        'total_cost': total_cost,
        'total_profit': total_profit,
        'total_sales': total_sales,
        'total_units': total_units,
        'period': period,
        'from_date': from_date,
        'to_date': to_date,
        'error': error
    })