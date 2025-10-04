# VipraTech Assignment – Django + Stripe

## Overview
Single-page Django app showing 3 fixed products. Users can buy using Stripe test mode and see paid orders immediately.

## Assumptions
- Single-page UX
- Stripe PaymentIntent for payment
- Unique payment_intent prevents double charge
- Products predefined in admin

## Flow
1. User selects product + quantity
2. Click Buy → creates PaymentIntent
3. Order saved in DB
4. Paid orders shown in "My Orders" list

## How double charge is avoided
- Unique constraint on payment_intent
- Refreshing form won't create duplicate

## Setup / Run Steps
1. Clone repo
```bash
git clone <repo>
cd vipratech-assignment

# Create virtual environment and install dependencies
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt

# .env
STRIPE_PUBLIC_KEY=pk_test_...
STRIPE_SECRET_KEY=sk_test_...

# Apply migrations
python manage.py migrate

# Run server
python manage.py runserver

AI-assist.md
# AI Assistance Report

## Tools Used
- ChatGPT (GPT-5) for:
  - Generating Django views and templates
  - Stripe integration guidance
  - Frontend improvements and modern UI layout
  - Debugging and error handling

## Where Used
- `views.py` for Stripe checkout session creation
- `index.html` for product display and order list
- `settings.py` for environment variable handling
- UI design suggestions for Bootstrap layout and modern look