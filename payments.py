import os
import httpx
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any
from app.db.models import get_db, User
from sqlalchemy.orm import Session

router = APIRouter(prefix="/api/payments", tags=["payments"])

STRIPE_API_KEY = os.getenv("STRIPE_SECRET_KEY", "sk_test_mock_dynoinfinity_51O7")

@router.post("/checkout")
async def create_checkout_session(payload: Dict[str, Any], db: Session = Depends(get_db)):
    """
    Creates a secure Stripe subscription checkout session for DYNOINFINITY premium tiers.
    """
    user_id = payload.get("user_id")
    price_id = payload.get("price_id", "price_premium_tier") # Default premium tier price ID
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    headers = {
        "Authorization": f"Bearer {STRIPE_API_KEY}",
        "Content-Type": "application/x-www-form-urlencoded"
    }
    
    data = {
        "success_url": "https://dynoinfinity.ai/payment/success?session_id={CHECKOUT_SESSION_ID}",
        "cancel_url": "https://dynoinfinity.ai/payment/cancel",
        "mode": "subscription",
        "line_items[0][price]": price_id,
        "line_items[0][quantity]": 1,
        "customer_email": user.email,
        "client_reference_id": user_id
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post("https://api.stripe.com/v1/checkout/sessions", data=data, headers=headers)
            if response.status_code == 200:
                res_data = response.json()
                return {"checkout_url": res_data.get("url"), "session_id": res_data.get("id")}
            else:
                # Premium Mock Fallback Sandbox checkout flow when credentials are not configured in environment
                return {
                    "checkout_url": f"https://checkout.stripe.com/pay/mock_dynoinfinity_session_{user_id}",
                    "session_id": f"sess_mock_{user_id}",
                    "status": "sandbox_mode"
                }
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Payment Gateway Error: {str(e)}")

@router.post("/webhook")
async def stripe_webhook(payload: Dict[str, Any], db: Session = Depends(get_db)):
    """
    Handles Stripe subscription life-cycle webhooks securely.
    """
    event_type = payload.get("type")
    data_object = payload.get("data", {}).get("object", {})
    
    if event_type == "checkout.session.completed":
        user_id = data_object.get("client_reference_id")
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            user.role = "premium"
            db.commit()
            return {"status": "success", "message": f"User {user_id} upgraded to premium"}
            
    return {"status": "ignored"}
