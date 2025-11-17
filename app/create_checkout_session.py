import stripe
from app.config import settings

stripe.api_key = settings.STRIPE_SECRET_KEY

def create_checkout_session():
  session = stripe.checkout.Session.create(
    line_items = [{
      'price_data': {
        'currency': 'usd',
        'product_data': {
          'name': 'T-shirt',
        },
        'unit_amount': 2000,
      },
      'quantity': 1,
    }],
    mode = 'payment',
    ui_mode = 'embedded',
    return_url = f'{settings.STRIPE_RETURN_URL}' + '?session_id={CHECKOUT_SESSION_ID}',
  )

  return {"clientSecret": session.client_secret}