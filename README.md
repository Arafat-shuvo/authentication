# Django Authentication — Beginner to Practical

A step-by-step learning project showing how Django's built-in authentication works: registration, login, sessions, protected pages, and logout.

## What you will learn

1. User registration: receive form data with request.POST, validate it, and create a user with User.objects.create_user().
2. Password security: Django hashes passwords; never save plain-text passwords.
3. Login: authenticate() checks credentials and login() starts an authenticated session.
4. Protected page: @login_required blocks anonymous visitors.
5. Logout: logout() ends the session. This project submits logout as a POST request.
6. Messages and CSRF: show success/error feedback and protect POST forms with the CSRF token.

## Project structure

- project/manage.py — Django command-line tool
- project/project/settings.py — project configuration
- project/project/urls.py — main URL routing
- project/app/views.py — registration, login, dashboard and logout logic
- project/app/urls.py — app URL routing
- project/app/templates/ — HTML pages
- project/app/models.py — example StudentModel
- requirements.txt — Python dependencies

## 1. Setup on Ubuntu / Linux

Clone the repository and enter the Django project folder:

    git clone https://github.com/Arafat-shuvo/authentication.git
    cd authentication/project

Create and activate a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r ../requirements.txt

## 2. Prepare the database

    python manage.py migrate

Django's built-in auth, contenttypes and sessions apps create the tables needed for users and sessions.

## 3. Run the development server

    python manage.py runserver

Open these addresses:

- Registration: http://127.0.0.1:8000/
- Login: http://127.0.0.1:8000/login/
- Dashboard: http://127.0.0.1:8000/home/

Create an account first, then log in. Try opening /home/ in a private browser window: Django should redirect you to the login page.

## Understand the code step by step

### Step A — Registration form

Every input needs a name attribute. Example: <input name="student_name">. The name becomes the key Django reads from request.POST. The form also includes {% csrf_token %} to protect the POST request.

### Step B — Read submitted data

    username = request.POST.get("student_name", "").strip()
    password = request.POST.get("password", "")

request.POST contains submitted fields. get() safely reads a field, and strip() removes extra spaces from text fields.

### Step C — Create a user safely

    User.objects.create_user(username=username, email=email, password=password)

Use create_user(), not User.objects.create() with a raw password. Django hashes the password before storing it.

### Step D — Authenticate and log in

    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)

authenticate() checks the credentials. login() stores the authenticated user's ID in the session, and the browser receives a session cookie.

### Step E — Protect a page

    @login_required(login_url="login_page")
    def home_page(request):
        return render(request, "home.html")

Without a valid login session, a visitor cannot access the dashboard.

### Step F — Log out

    logout(request)

This clears the authenticated user from the current session. The project submits logout as POST and includes a CSRF token.

## Important concepts

| Concept | Meaning |
|---|---|
| Authentication | Verifying who a user is |
| Authorization | Deciding what an authenticated user may access |
| User model | Django's built-in user account model |
| Password hashing | Storing a one-way password hash instead of plain text |
| Session | Server-side state that keeps a user logged in |
| CSRF token | Protection against forged cross-site form submissions |
| Decorator | A wrapper such as @login_required that adds behavior to a view |

## Practice tasks

1. Register two accounts and test duplicate username validation.
2. Enter mismatched passwords and observe the error message.
3. Try logging in with an incorrect password.
4. Open the dashboard without logging in.
5. Add a profile page showing the logged-in user's first name and email.
6. Read about Django's UserCreationForm and compare it with this manual form approach.

## Security notes

- This is a learning project, not a production deployment template.
- Do not commit real user data or a populated SQLite database.
- Move SECRET_KEY into an environment variable before deployment.
- Set DEBUG = False and configure ALLOWED_HOSTS for production.
- Use HTTPS in production.
- Never print or log users' passwords.
- Django's password validators are enabled in the project settings.

## Official documentation

- https://docs.djangoproject.com/en/stable/topics/auth/
- https://docs.djangoproject.com/en/stable/topics/auth/default/
- https://docs.djangoproject.com/en/stable/topics/http/sessions/
- https://docs.djangoproject.com/en/stable/howto/csrf/
