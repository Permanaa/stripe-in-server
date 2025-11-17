import stripe

def session_status(session_id: str):
  session = stripe.checkout.Session.retrieve(session_id)
  return {"status": session.status}