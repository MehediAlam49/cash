# ManageCash/views.py
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login, logout,update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib import messages
from django.db.models import Sum
from .forms import *
from .models import *


def registerPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        user_type = request.POST.get('user_type')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Check if passwords match
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('registerPage')

        # Check if username exists
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('registerPage')

        # Check if email exists
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('registerPage')

        # Create user
        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            user_type=user_type,
            password=password,
        )
        if user:
            ProfileModel.objects.create(
                user = user,
            )
        messages.success(request, "Account created successfully. Please log in.")
        return redirect('loginPage')

    return render(request, 'registerPage.html')


def loginPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('home')  
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'loginPage.html')


def logoutPage(request):
    logout(request)
    return redirect('loginPage')
@login_required
def home(request):
    return render(request,'home.html')



@login_required
def changePassword(request):
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        user = request.user

        if not user.check_password(current_password):
            messages.error(request, "Current password is incorrect.")
            return render(request, 'changePasswordPage.html')

        if new_password != confirm_password:
            messages.error(request, "New passwords do not match.")
            return render(request, 'changePasswordPage.html')

        user.set_password(new_password)
        user.save()

        update_session_auth_hash(request, user)

        messages.success(request, "Password changed successfully.")
        return redirect('profile') 

    return render(request, 'changePasswordPage.html')


def profile(request):
    return render(request,'profile.html')

def updateProfile(request):
    profile = request.user.profile 

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('profile') 
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'updateProfile.html', {'form': form})



@login_required
def dashboard_view(request):
    user = request.user
    total_income = AddCash.objects.filter(user=user).aggregate(total=Sum('amount'))['total'] or 0
    total_expense = Expense.objects.filter(user=user).aggregate(total=Sum('amount'))['total'] or 0
    balance = total_income - total_expense

    income_list = list(AddCash.objects.filter(user=user).values('datetime', 'amount', 'source'))
    for item in income_list:
        item.update({'type': 'Income', 'label': item.pop('source')})

    expense_list = list(Expense.objects.filter(user=user).values('datetime', 'amount', 'description'))
    for item in expense_list:
        item.update({'type': 'Expense', 'label': item.pop('description')})

    recent = sorted(income_list + expense_list, key=lambda x: x['datetime'], reverse=True)[:10]

    context = {'total_income': total_income, 'total_expense': total_expense, 'balance': balance, 'recent': recent}
    return render(request, 'home.html', context)


@login_required
def edit_cash_view(request, pk):
    cash = get_object_or_404(AddCash, pk=pk, user=request.user)
    if request.method == 'POST':
        form = AddCashForm(request.POST, instance=cash)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cash entry updated!')
            return redirect('transactions')
    else:
        form = AddCashForm(instance=cash)
    return render(request, 'transaction_form.html', {
        'form': form, 'title': 'Edit Cash', 'submit_label': 'Update'
    })


@login_required
def delete_cash_view(request, pk):
    cash = get_object_or_404(AddCash, pk=pk, user=request.user)
    if request.method == 'POST':
        cash.delete()
        messages.success(request, 'Cash entry deleted!')
        return redirect('transactions')
    return render(request, 'confirm_delete.html', {'item': cash, 'type': 'Cash'})


@login_required
def edit_expense_view(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, 'Expense updated!')
            return redirect('transactions')
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'transaction_form.html', {
        'form': form, 'title': 'Edit Expense', 'submit_label': 'Update'
    })


@login_required
def delete_expense_view(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted!')
        return redirect('transactions')
    return render(request, 'confirm_delete.html', {'item': expense, 'type': 'Expense'})


# @login_required
# def profile_view(request):
#     if request.method == 'POST':
#         form = ProfileForm(request.POST, instance=request.user)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Profile updated!')
#             return redirect('profile')
#     else:
#         form = ProfileForm(instance=request.user)
#     return render(request, 'ManageCash/profile.html', {'form': form})


@login_required
def addcash_view(request):
    if request.method == 'POST':
        form = AddCashForm(request.POST)
        if form.is_valid():
            cash = form.save(commit=False)
            cash.user = request.user
            cash.save()
            messages.success(request, 'Cash added!')
            return redirect('home')
    else:
        form = AddCashForm()
    return render(request, 'transaction_form.html', {'form': form, 'title': 'Add Cash', 'submit_label': 'Add Cash'})


@login_required
def expense_view(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            exp = form.save(commit=False)
            exp.user = request.user
            exp.save()
            messages.success(request, 'Expense added!')
            return redirect('home')
    else:
        form = ExpenseForm()
    return render(request, 'transaction_form.html', {'form': form, 'title': 'Add Expense', 'submit_label': 'Add Expense'})


@login_required
def transactions_view(request):
    income = AddCash.objects.filter(user=request.user)
    expenses = Expense.objects.filter(user=request.user)
    return render(request, 'transactions.html', {'income': income, 'expenses': expenses})
