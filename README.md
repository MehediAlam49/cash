# Contents

- [ManageCash](#managecash)
- [Description](#description)
- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [Data Flow Diagram](#data-flow-diagram)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Run the Development Server](#run-the-development-server)
- [Environment Variables](#environment-variables)
- [Usage](#usage)
- [Page-by-Page Guide](#page-by-page-guide)
  - [1. Login Page](#1-login-page)
  - [2. Registration Page](#2-registration-page)
  - [3. Dashboard Page](#3-dashboard-page)
  - [4. Add Cash Page](#4-add-cash-page)
  - [5. Add Expense Page](#5-add-expense-page)
  - [6. Transactions Page](#6-transactions-page)
  - [7. Edit and Delete Transaction Pages](#7-edit-and-delete-transaction-pages)
  - [8. Profile Page](#8-profile-page)
  - [9. Update Profile Page](#9-update-profile-page)
  - [10. Change Password Page](#10-change-password-page)
  - [11. Logout and Admin Pages](#11-logout-and-admin-pages)
- [Application Tools Setup](#application-tools-setup)
  - [1. Project and App Layout](#1-project-and-app-layout)
  - [2. Data Models](#2-data-models)
  - [3. Forms](#3-forms)
  - [4. Views and Access Control](#4-views-and-access-control)
  - [5. URL Configuration](#5-url-configuration)
  - [6. Templates and Shared Assets](#6-templates-and-shared-assets)
  - [7. Database and Migrations](#7-database-and-migrations)
  - [8. Static Files and Uploaded Media](#8-static-files-and-uploaded-media)
  - [9. Admin Registration](#9-admin-registration)
- [Django Template Setup](#django-template-setup)
- [Context Data](#context-data)
- [Navigation Pages](#navigation-pages)
- [Alternative Functionalities](#alternative-functionalities)
- [License](#license)
- [Contact](#contact)

# ManageCash

## Description

ManageCash is a Django web application for tracking personal cash inflows, expenses, and the resulting balance. It is intended for individuals and small teams who need a straightforward, account-scoped view of recent financial activity without a separate accounting service.

## Key Features

- **Account management:** Register, authenticate, log out, and change passwords.
- **Profile management:** Update name, phone number, and profile photo.
- **Income tracking:** Record cash source, timestamp, amount, and optional description.
- **Expense tracking:** Record expense description, timestamp, and amount.
- **Dashboard summaries:** View total income, total expenses, balance, and the ten most recent transactions.
- **Transaction CRUD:** Edit or delete only the signed-in user’s income and expense records.
- **Responsive interface:** Django templates use Bootstrap 5 and Bootstrap Icons.

## Tech Stack

| Layer          | Technology                                               |
| -------------- | -------------------------------------------------------- |
| Backend        | Python, Django 5.2                                       |
| Database       | SQLite 3 for local development                           |
| Forms          | Django Forms, `django-crispy-forms`, `crispy-bootstrap5` |
| Media          | Pillow                                                   |
| Frontend       | Django Templates, Bootstrap 5.3.3, Bootstrap Icons       |
| Authentication | Django auth with `ManageCash.CustomUser`                 |

## Data Flow Diagram

The diagram below is an inline SVG. Its vectors remain sharp at any size, while CSS animation moves the flow lines in the browser to show how requests and account-scoped data move through the application.

<svg viewBox="0 0 900 360" role="img" aria-labelledby="dfd-title dfd-description" style="display:block;width:100%;height:auto;max-width:900px;background:#101820;border-radius:12px;padding:20px;box-sizing:border-box">
	<title id="dfd-title">ManageCash animated data flow diagram</title>
	<desc id="dfd-description">A user interacts with Django templates. Requests pass through authenticated views to the SQLite database, and responses return to the dashboard and transaction pages.</desc>
	<style>
		.dfd-label{font:600 16px system-ui,sans-serif;fill:#f4f7f5}.dfd-detail{font:13px system-ui,sans-serif;fill:#b8c8c1}.dfd-node{fill:#1c2b35;stroke:#65d6a2;stroke-width:2}.dfd-node-accent{fill:#21352e;stroke:#f3bd5b;stroke-width:2}.dfd-flow{fill:none;stroke:#65d6a2;stroke-width:3;stroke-dasharray:10 12;animation:dfd-flow 1.8s linear infinite}.dfd-flow-reverse{fill:none;stroke:#f3bd5b;stroke-width:3;stroke-dasharray:10 12;animation:dfd-flow-reverse 1.8s linear infinite}@keyframes dfd-flow{to{stroke-dashoffset:-44}}@keyframes dfd-flow-reverse{to{stroke-dashoffset:44}}
	</style>
	<defs>
		<marker id="arrow-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#65d6a2"/></marker>
		<marker id="arrow-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#f3bd5b"/></marker>
	</defs>
	<rect class="dfd-node" x="30" y="135" width="170" height="90" rx="8"/><text class="dfd-label" x="115" y="173" text-anchor="middle">User</text><text class="dfd-detail" x="115" y="197" text-anchor="middle">Browser session</text>
	<rect class="dfd-node" x="270" y="135" width="190" height="90" rx="8"/><text class="dfd-label" x="365" y="173" text-anchor="middle">Django templates</text><text class="dfd-detail" x="365" y="197" text-anchor="middle">Forms and pages</text>
	<rect class="dfd-node-accent" x="530" y="135" width="165" height="90" rx="8"/><text class="dfd-label" x="612" y="173" text-anchor="middle">Authenticated views</text><text class="dfd-detail" x="612" y="197" text-anchor="middle">Scoped business logic</text>
	<rect class="dfd-node" x="765" y="135" width="105" height="90" rx="8"/><text class="dfd-label" x="817" y="173" text-anchor="middle">SQLite</text><text class="dfd-detail" x="817" y="197" text-anchor="middle">Models</text>
	<path class="dfd-flow" marker-end="url(#arrow-green)" d="M200 155 H270"/><path class="dfd-flow" marker-end="url(#arrow-green)" d="M460 155 H530"/><path class="dfd-flow" marker-end="url(#arrow-green)" d="M695 155 H765"/>
	<path class="dfd-flow-reverse" marker-end="url(#arrow-gold)" d="M765 205 H695"/><path class="dfd-flow-reverse" marker-end="url(#arrow-gold)" d="M530 205 H460"/><path class="dfd-flow-reverse" marker-end="url(#arrow-gold)" d="M270 205 H200"/>
	<text class="dfd-detail" x="450" y="75" text-anchor="middle">Request: login, add, edit, delete</text><text class="dfd-detail" x="450" y="315" text-anchor="middle">Response: dashboard totals, transactions, messages</text>
</svg>

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Git
- A virtual environment tool such as `venv`

### Installation

```bash
git clone https://github.com/MehediAlam49/cash.git
cd cash/caloriecounter
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

Install dependencies and apply migrations:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py migrate
```

Create an administrator when needed:

```bash
python manage.py createsuperuser
```

### Run the Development Server

```bash
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in a browser. The admin interface is available at <http://127.0.0.1:8000/admin/>.

## Environment Variables

The current development settings do not require environment variables. Before deployment, move secrets and deployment settings out of source control. A practical `.env` file could contain:

```env
DJANGO_SECRET_KEY=replace-with-a-long-random-value
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=example.com,www.example.com
```

The project currently defines these settings directly in `caloriecounter/settings.py`; loading the values above requires adding a configuration layer such as `python-decouple` before production use. Never reuse the committed development secret key in a deployed environment.

## Usage

1. Open `/registerPage/` and create an account.
2. Sign in at `/`.
3. Add income at `/addcash/` or an expense at `/expense/`.
4. Review totals and recent activity on `/home/`.
5. View, edit, or delete records on `/transactions/`.
6. Update account details from `/profile/` and change the password from `/changePassword/`.

Example request flow:

```text
Register -> Login -> Add Cash / Add Expense -> Dashboard -> Transactions
```

## Page-by-Page Guide

Follow the pages in this order when testing the application. Every page is connected to a named Django URL, a view in `ManageCash/views.py`, and one template in `ManageCash/templates/`.

### 1. Login Page

- **URL name:** `loginPage`
- **Path:** `/`
- **Template:** `loginPage.html`
- **View:** `loginPage`
- **Access:** Public

The page accepts a username and password. On success, Django creates an authenticated session and redirects to `home`. Invalid credentials remain on the login page with a message.

```html
<form method="POST">
  {% csrf_token %}
  <input type="text" name="username" required autocomplete="username" />
  <input
    type="password"
    name="password"
    required
    autocomplete="current-password"
  />
  <button type="submit">Login</button>
</form>
<a href="{% url 'registerPage' %}">Create an account</a>
```

```python
user = authenticate(username=username, password=password)
if user is not None:
		login(request, user)
		return redirect('home')
```

The visible “Forgot?” link is currently a placeholder; password recovery is not implemented.

### 2. Registration Page

- **URL name:** `registerPage`
- **Path:** `/registerPage/`
- **Template:** `registerPage.html`
- **View:** `registerPage`
- **Access:** Public

The page collects a username, email, user type, password, and confirmation password. The view checks password equality, username uniqueness, and email uniqueness before creating a `CustomUser` and an associated `ProfileModel`.

```html
<form method="POST" enctype="multipart/form-data">
  {% csrf_token %}
  <input name="username" required />
  <input type="email" name="email" required />
  <select name="user_type" required>
    <option value="Admin">Admin</option>
    <option value="Guest">Guest</option>
  </select>
  <input type="password" name="password" required />
  <input type="password" name="confirm_password" required />
  <button type="submit">Sign Up</button>
</form>
```

```python
user = CustomUser.objects.create_user(
		username=username,
		email=email,
		user_type=user_type,
		password=password,
)
ProfileModel.objects.create(user=user)
```

The current view creates the profile record but does not save the registration form’s `profile` file input. Uploads are handled later by the profile update page.

### 3. Dashboard Page

- **URL name:** `home`
- **Path:** `/home/`
- **Template:** `home.html`
- **View:** `dashboard_view`
- **Access:** Authenticated users only

The dashboard calculates totals for the current user, derives the balance as income minus expenses, combines both transaction types, sorts them by date, and displays the ten newest records.

```python
total_income = AddCash.objects.filter(user=request.user).aggregate(
		total=Sum('amount')
)['total'] or 0
total_expense = Expense.objects.filter(user=request.user).aggregate(
		total=Sum('amount')
)['total'] or 0
context = {
		'total_income': total_income,
		'total_expense': total_expense,
		'balance': total_income - total_expense,
		'recent': recent,
}
return render(request, 'home.html', context)
```

```django
<p>Total income: ৳{{ total_income }}</p>
<p>Total expense: ৳{{ total_expense }}</p>
<p>Balance: ৳{{ balance }}</p>

{% for transaction in recent %}
	<tr>
		<td>{{ transaction.datetime|date:"Y-m-d H:i" }}</td>
		<td>{{ transaction.type }}</td>
		<td>{{ transaction.label }}</td>
		<td>৳{{ transaction.amount }}</td>
	</tr>
{% empty %}
	<tr><td colspan="4">No transactions yet.</td></tr>
{% endfor %}
```

### 4. Add Cash Page

- **URL name:** `addcash`
- **Path:** `/addcash/`
- **Template:** `transaction_form.html`
- **View:** `addcash_view`
- **Form:** `AddCashForm`
- **Access:** Authenticated users only

This page records an income source, date and time, amount, and optional description. The shared transaction template receives `title="Add Cash"` and `submit_label="Add Cash"`.

```python
if request.method == 'POST':
		form = AddCashForm(request.POST)
		if form.is_valid():
				cash = form.save(commit=False)
				cash.user = request.user
				cash.save()
				return redirect('home')
```

```django
{% url 'addcash' %}
{% csrf_token %}
{{ form.as_p }}
<button type="submit">{{ submit_label }}</button>
```

The user is assigned on the server, so the browser never chooses the owner of a new cash record.

### 5. Add Expense Page

- **URL name:** `expense`
- **Path:** `/expense/`
- **Template:** `transaction_form.html`
- **View:** `expense_view`
- **Form:** `ExpenseForm`
- **Access:** Authenticated users only

This page records an expense description, amount, and date and time. It reuses the same template as income with `title="Add Expense"` and `submit_label="Add Expense"`.

```python
form = ExpenseForm(request.POST or None)
if request.method == 'POST' and form.is_valid():
		expense = form.save(commit=False)
		expense.user = request.user
		expense.save()
		return redirect('home')
```

```django
<form method="post">
	{% csrf_token %}
	{{ form.as_p }}
	<button type="submit">{{ submit_label }}</button>
</form>
```

### 6. Transactions Page

- **URL name:** `transactions`
- **Path:** `/transactions/`
- **Template:** `transactions.html`
- **View:** `transactions_view`
- **Access:** Authenticated users only

The page displays separate income and expense tables. Both querysets are filtered by `request.user`, preventing one account’s records from appearing in another account’s page.

```python
income = AddCash.objects.filter(user=request.user)
expenses = Expense.objects.filter(user=request.user)
return render(request, 'transactions.html', {
		'income': income,
		'expenses': expenses,
})
```

```django
{% for cash in income %}
	<tr>
		<td>{{ cash.datetime|date:"Y-m-d H:i" }}</td>
		<td>{{ cash.source }}</td>
		<td>৳{{ cash.amount }}</td>
		<td><a href="{% url 'edit_cash' cash.pk %}">Edit</a></td>
	</tr>
{% empty %}
	<tr><td colspan="4">No income recorded.</td></tr>
{% endfor %}
```

### 7. Edit and Delete Transaction Pages

- **Edit income:** `/cash/<int:pk>/edit/`, URL name `edit_cash`
- **Delete income:** `/cash/<int:pk>/delete/`, URL name `delete_cash`
- **Edit expense:** `/expense/<int:pk>/edit/`, URL name `edit_expense`
- **Delete expense:** `/expense/<int:pk>/delete/`, URL name `delete_expense`
- **Templates:** `transaction_form.html` and `confirm_delete.html`
- **Access:** Authenticated users only

Each view uses both the primary key and the signed-in user when looking up a record. This ownership check is essential: a user cannot edit or delete another user’s transaction merely by changing the numeric ID in the URL.

```python
cash = get_object_or_404(
		AddCash,
		pk=pk,
		user=request.user,
)
```

The edit page binds the existing object to its form:

```python
form = AddCashForm(request.POST or None, instance=cash)
if request.method == 'POST' and form.is_valid():
		form.save()
		return redirect('transactions')
```

The delete page requires a POST confirmation and returns to the transaction list:

```django
<p>Are you sure you want to delete this {{ type }}?</p>
<form method="post">
	{% csrf_token %}
	<button type="submit">Yes, Delete</button>
	<a href="{% url 'transactions' %}">Cancel</a>
</form>
```

### 8. Profile Page

- **URL name:** `profile`
- **Path:** `/profile/`
- **Template:** `profile.html`
- **View:** `profile`
- **Access:** Intended for authenticated users

The page reads the current user and its one-to-one profile to display the username, full name, user type, email, phone, and profile photo. The update action links to `updateProfile`.

```django
<h4>@{{ request.user.username }}</h4>
<div>{{ request.user.profile.fullName }}</div>
<div>{{ request.user.email }}</div>
<div>{{ request.user.profile.phone }}</div>
<a href="{% url 'updateProfile' %}">Update Profile</a>
```

### 9. Update Profile Page

- **URL name:** `updateProfile`
- **Path:** `/updateProfile/`
- **Template:** `updateProfile.html`
- **View:** `updateProfile`
- **Form:** `ProfileForm`
- **Access:** Intended for authenticated users

The form edits `fullName`, `phone`, and `profilePhoto` on the user’s existing `ProfileModel`. Because the form uses `request.FILES`, the HTML form must include `enctype="multipart/form-data"`.

```python
profile = request.user.profile
if request.method == 'POST':
		form = ProfileForm(request.POST, request.FILES, instance=profile)
		if form.is_valid():
				form.save()
				return redirect('profile')
else:
		form = ProfileForm(instance=profile)
```

```django
<form method="POST" enctype="multipart/form-data">
	{% csrf_token %}
	{{ form }}
	<button type="submit">Update Profile</button>
</form>
```

### 10. Change Password Page

- **URL name:** `changePassword`
- **Path:** `/changePassword/`
- **Template:** `changePasswordPage.html`
- **View:** `changePassword`
- **Access:** Authenticated users only

The page accepts the current password, a new password, and its confirmation. The view verifies the current password, checks the two new values, saves the hashed password, and calls `update_session_auth_hash` so the user remains signed in.

```html
<form method="POST">
  {% csrf_token %}
  <input type="password" name="current_password" required />
  <input type="password" name="new_password" required />
  <input type="password" name="confirm_password" required />
  <button type="submit">Update Password</button>
</form>
```

```python
if not user.check_password(current_password):
		messages.error(request, 'Current password is incorrect.')
elif new_password != confirm_password:
		messages.error(request, 'New passwords do not match.')
else:
		user.set_password(new_password)
		user.save()
		update_session_auth_hash(request, user)
```

### 11. Logout and Admin Pages

- **Logout URL name:** `logoutPage`
- **Logout path:** `/logoutPage/`
- **Admin path:** `/admin/`
- **Templates:** Django admin templates for the admin site

Logout clears the session and redirects to `loginPage`:

```django
<a href="{% url 'logoutPage' %}">Logout</a>
```

The admin site is registered in `ManageCash/admin.py` for `CustomUser`, `ProfileModel`, `AddCash`, and `Expense`. Create an administrator with `python manage.py createsuperuser` before opening `/admin/`.

## Application Tools Setup

### 1. Project and App Layout

Run commands from the directory that contains `manage.py`:

```text
cash/
└── caloriecounter/
		├── manage.py
		├── caloriecounter/       # Project settings, root URLs, ASGI, WSGI
		└── ManageCash/           # Authentication, finance models, views, forms
				├── migrations/
				└── templates/
						└── master/       # Shared base template and navigation
```

The project includes `ManageCash` in `INSTALLED_APPS` and sets the custom authentication model:

```python
INSTALLED_APPS = [
		# Django apps...
		'ManageCash',
]

AUTH_USER_MODEL = 'ManageCash.CustomUser'
```

### 2. Data Models

The four models define the account, profile, income, and expense data:

```python
class CustomUser(AbstractUser):
		user_type = models.CharField(
				choices=[('Admin', 'Admin'), ('Guest', 'Guest')],
				max_length=100,
				null=True,
				blank=True,
		)

class ProfileModel(models.Model):
		user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
		fullName = models.CharField(max_length=150, null=True)
		phone = models.CharField(max_length=15, null=True)
		profilePhoto = models.ImageField(upload_to='profile-photo/', null=True)

class AddCash(models.Model):
		user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
		source = models.CharField(max_length=150)
		datetime = models.DateTimeField()
		amount = models.DecimalField(max_digits=12, decimal_places=2)
		description = models.TextField(blank=True)

class Expense(models.Model):
		user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
		description = models.CharField(max_length=255)
		amount = models.DecimalField(max_digits=12, decimal_places=2)
		datetime = models.DateTimeField()
```

Income and expense models order records newest first. Both transaction models reference `CustomUser`, which enables account-scoped queries.

### 3. Forms

`ProfileForm`, `AddCashForm`, and `ExpenseForm` are model forms. The transaction forms use an HTML `datetime-local` input:

```python
class AddCashForm(forms.ModelForm):
		datetime = forms.DateTimeField(
				widget=forms.DateTimeInput(attrs={'type': 'datetime-local'})
		)

		class Meta:
				model = AddCash
				fields = ['source', 'datetime', 'amount', 'description']
```

Use `instance=record` for edits and `commit=False` when the view must assign `request.user` before saving:

```python
form = AddCashForm(request.POST, instance=record)
cash = form.save(commit=False)
cash.user = request.user
cash.save()
```

### 4. Views and Access Control

Views use Django shortcuts and authentication helpers:

```python
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

@login_required
def transactions_view(request):
		income = AddCash.objects.filter(user=request.user)
		expenses = Expense.objects.filter(user=request.user)
		return render(request, 'transactions.html', {
				'income': income,
				'expenses': expenses,
		})
```

For every private read, update, or delete operation, keep both protections: require authentication and filter the object by `request.user`.

### 5. URL Configuration

The root project delegates all application routes to `ManageCash.urls`:

```python
# caloriecounter/urls.py
urlpatterns = [
		path('admin/', admin.site.urls),
		path('', include('ManageCash.urls')),
]
```

Add application routes with a stable URL name so templates can reverse them:

```python
# ManageCash/urls.py
path('transactions/', transactions_view, name='transactions'),
path('cash/<int:pk>/edit/', edit_cash_view, name='edit_cash'),
path('cash/<int:pk>/delete/', delete_cash_view, name='delete_cash'),
```

### 6. Templates and Shared Assets

`master/base.html` loads Bootstrap CSS, Bootstrap Icons, and Bootstrap JavaScript. Child pages inherit the layout and fill the `body` block:

```django
{% extends 'master/base.html' %}

{% block title %}Transactions{% endblock %}

{% block body %}
	<h3>All Transactions</h3>
{% endblock body %}
```

The base template includes `master/navbar.html`, where navigation uses `{% url %}` tags. Keep shared navigation in this file so route changes do not require editing every page.

### 7. Database and Migrations

The default development database is SQLite at `caloriecounter/db.sqlite3`. After changing a model, create and apply migrations:

```bash
python manage.py makemigrations ManageCash
python manage.py migrate
python manage.py showmigrations
```

Check the project before running it:

```bash
python manage.py check
```

### 8. Static Files and Uploaded Media

Static assets use `STATIC_URL = 'static/'`. Profile photos use the `profile-photo/` upload path. For a complete media setup, add development media settings and serve them from the root URL configuration:

```python
# caloriecounter/settings.py
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

```python
# caloriecounter/urls.py, development only
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

Uploaded media should use durable object storage or a managed volume in production. Do not treat the local `media/` directory as a deployment backup.

### 9. Admin Registration

The app exposes all four data models in Django Admin:

```python
# ManageCash/admin.py
from django.contrib import admin
from .models import AddCash, CustomUser, Expense, ProfileModel

admin.site.register(CustomUser)
admin.site.register(ProfileModel)
admin.site.register(AddCash)
admin.site.register(Expense)
```

Create an admin account and then sign in at `/admin/`:

```bash
python manage.py createsuperuser
python manage.py runserver
```

## Django Template Setup

Templates are discovered through the installed `ManageCash` app because `APP_DIRS` is enabled. Extend the shared layout and provide the `body` block:

```django
{% extends 'master/base.html' %}

{% block title %}Dashboard | ManageCash{% endblock %}

{% block body %}
	<main class="container py-4">
		<h1>Dashboard</h1>
	</main>
{% endblock body %}
```

The shared layout includes the navigation and Bootstrap assets:

```django
{% include 'master/navbar.html' %}
{% block body %}{% endblock body %}
```

## Context Data

The dashboard view sends summary values and a normalized recent-activity list to `home.html`:

```python
{
		'total_income': Decimal('2500.00'),
		'total_expense': Decimal('875.00'),
		'balance': Decimal('1625.00'),
		'recent': [
				{
						'datetime': transaction_datetime,
						'amount': Decimal('500.00'),
						'type': 'Income',
						'label': 'Salary',
				},
		],
}
```

Transaction lists use the following context keys in `transactions.html`:

```python
{
		'income': AddCash.objects.filter(user=request.user),
		'expenses': Expense.objects.filter(user=request.user),
}
```

## Navigation Pages

Use Django URL names instead of hard-coding paths in templates:

```django
<a href="{% url 'home' %}">Dashboard</a>
<a href="{% url 'addcash' %}">Add cash</a>
<a href="{% url 'expense' %}">Add expense</a>
<a href="{% url 'transactions' %}">Transactions</a>
<a href="{% url 'profile' %}">Profile</a>
<a href="{% url 'logoutPage' %}">Log out</a>
```

| URL name                          | Path                               | Purpose                |
| --------------------------------- | ---------------------------------- | ---------------------- |
| `loginPage`                       | `/`                                | Sign in                |
| `registerPage`                    | `/registerPage/`                   | Create an account      |
| `home`                            | `/home/`                           | Dashboard              |
| `addcash`                         | `/addcash/`                        | Add income             |
| `expense`                         | `/expense/`                        | Add expense            |
| `transactions`                    | `/transactions/`                   | List transactions      |
| `edit_cash` / `delete_cash`       | `/cash/<int:pk>/.../`              | Manage income          |
| `edit_expense` / `delete_expense` | `/expense/<int:pk>/.../`           | Manage expenses        |
| `profile` / `updateProfile`       | `/profile/`, `/updateProfile/`     | View or update profile |
| `changePassword` / `logoutPage`   | `/changePassword/`, `/logoutPage/` | Account actions        |

## Alternative Functionalities

These are useful production extensions but are not included in the current project:

- **Reporting:** Monthly summaries, charts, CSV export, and PDF statements.
- **Categories and budgets:** Categorize expenses and alert users when budgets are exceeded.
- **Recurring transactions:** Schedule repeated income or expense entries.
- **Multi-currency support:** Store currency per account and convert using a trusted provider.
- **API access:** Add Django REST Framework endpoints with token authentication.
- **Deployment operations:** PostgreSQL, object storage for media, structured logging, backups, CI, and monitoring.
- **Security hardening:** Environment-based settings, secure cookies, HTTPS, CSRF trusted origins, rate limiting, and automated dependency updates.

## License

This project is licensed under the [MIT License](LICENSE).

[Back to Contents](#contents)

## Contact

**Project maintainer:** Mehedi Alam  
**Email:** [mehedialam806@gmail.com](mailto:mehedialam806@gmail.com)  
**Repository:** [github.com/MehediAlam49/cash](https://github.com/MehediAlam49/cash)
