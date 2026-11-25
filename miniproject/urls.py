from django.contrib import admin
from django.urls import path
from hims import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_page, name='login'),
    path('register/', views.register_page, name='register'),
    path('dashboard/', views.dashboard_page, name='dashboard'),
    path('logout/', views.logout_page, name='logout'),
    path('stock/', views.stock_page, name='stock'),
    path('stock/add/', views.add_product, name='add_product'),
    path('stock/edit/<int:product_id>/', views.edit_product, name='edit_product'),
    path('stock/restock/<int:product_id>/', views.add_stock, name='add_stock'),
    path('stock/delete/<int:pk>/', views.delete_product, name='delete_product'),
    path('low-stock/', views.low_stock_page, name='low_stock'),
    path('billing/', views.billing_page, name='billing'),
    path('invoice/<int:sale_id>/',
     views.invoice_page, name='invoice'),
    path('invoice-history/',
     views.invoice_history, name='invoice_history'),
    path('profit/', views.profit_page, name='profit'),
]