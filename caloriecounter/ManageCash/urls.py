from django.urls import path
from ManageCash.views import *


urlpatterns = [
    path('', loginPage, name='loginPage'),
    path('registerPage/', registerPage, name='registerPage'),
    path('logoutPage/', logoutPage, name='logoutPage'),
    path('changePassword/', changePassword, name='changePassword'),

    path('profile/', profile, name='profile'),
    path('updateProfile/', updateProfile, name='updateProfile'),
    
    path('home/', dashboard_view, name='home'),
    path('addcash/', addcash_view, name='addcash'),
    path('expense/', expense_view, name='expense'),
    path('transactions/', transactions_view, name='transactions'),

     # Edit/Delete routes
    path('cash/<int:pk>/edit/', edit_cash_view, name='edit_cash'),
    path('cash/<int:pk>/delete/', delete_cash_view, name='delete_cash'),
    path('expense/<int:pk>/edit/', edit_expense_view, name='edit_expense'),
    path('expense/<int:pk>/delete/', delete_expense_view, name='delete_expense'),
]