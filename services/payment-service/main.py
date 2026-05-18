#!/usr/bin/env python3
"""Payment Service - Handles payment processing for orders."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import logging
from datetime import datetime
import random

app = FastAPI()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Metrics tracking
request_count = 0
error_count = 0
processing_time = 0

class PaymentRequest(BaseModel):
    order_id: str
    amount: float
    currency: str = "USD"
    method: str = "credit_card"

class PaymentResponse(BaseModel):
    payment_id: str
    order_id: str
    amount: float
    status: str
    timestamp: str

# Mock in-memory payment storage
payments_db = {}

@app.get("/health")
def health_check():
    """Health check endpoint for orchestration."""
    return {
        "status": "healthy",
        "service": "payment-service",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/process")
def process_payment(request: PaymentRequest):
    """Process a payment transaction."""
    global request_count, error_count
    request_count += 1
    
    logger.info(f"Processing payment for order {request.order_id}")
    
    try:
        # Simulate payment processing with occasional failures
        if random.random() < 0.05:  # 5% failure rate
            error_count += 1
            logger.error(f"Payment processing failed for order {request.order_id}")
            raise HTTPException(status_code=400, detail="Payment processing failed")
        
        payment_id = f"PAY-{datetime.now().timestamp()}"
        payments_db[payment_id] = {
            "order_id": request.order_id,
            "amount": request.amount,
            "currency": request.currency,
            "method": request.method,
            "status": "completed",
            "timestamp": datetime.now().isoformat()
        }
        
        logger.info(f"Payment {payment_id} processed successfully")
        return PaymentResponse(
            payment_id=payment_id,
            order_id=request.order_id,
            amount=request.amount,
            status="completed",
            timestamp=datetime.now().isoformat()
        )
    except Exception as e:
        error_count += 1
        logger.error(f"Error processing payment: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/payments/{payment_id}")
def get_payment_status(payment_id: str):
    """Retrieve payment status."""
    if payment_id not in payments_db:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    return payments_db[payment_id]

@app.get("/metrics")
def get_metrics():
    """Expose metrics for monitoring."""
    return {
        "service": "payment-service",
        "total_requests": request_count,
        "total_errors": error_count,
        "error_rate": error_count / max(request_count, 1),
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
