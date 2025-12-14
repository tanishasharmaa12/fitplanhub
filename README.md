<<<<<<< HEAD
# FitPlanHub

FitPlanHub is a simple fitness subscription web application built using Django.  
The project allows trainers to create fitness plans and users to browse, follow trainers, and subscribe to plans.

This project was developed as part of a learning task to understand full-stack development using Django.

---

## Features

- User and Trainer registration
- Login and logout functionality
- Role-based access (Trainer / User)
- Trainers can create fitness plans
- Users can subscribe to fitness plans
- Follow and unfollow trainers
- Personalized feed for users
- Responsive UI using Bootstrap

---

## Tech Stack

- Python 3
- Django
- SQLite
- HTML, CSS
- Bootstrap 5

---

## Project Structure

- `accounts` – handles authentication and user roles  
- `plans` – manages fitness plans  
- `subscriptions` – handles subscriptions and trainer follow system  
- `templates` – frontend HTML files  
- `static` – CSS and static assets  

---

## How to Run the Project

1. Clone the repository  
   
   git clone https://github.com/your-username/fitplanhub-django.git

2. Move into the project directory

  cd fitplanhub-django

3. Create and activate virtual environment

  python -m venv venv
  venv\Scripts\activate


4. Install dependencies

  pip install django


5. Run migrations

  python manage.py migrate


6. Start the server

  python manage.py runserver
=======
# fitplanhub
>>>>>>> f34d3186c49d0696a6926536de569663c9f7b8a1
