from fastapi import FastAPI, Depends, HTTPException, Response, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

from database import Base, engine, get_db
from models import User, Order
from auth import hash_password, verify_password, create_access_token, get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sec Order Platform API", version="2.0.0")

# Prometheus Metrics
ORDERS_CREATED = Counter("order_api_orders_created_total", "Total orders created")
AUTH_FAILURES = Counter("order_api_auth_failures_total", "Total failed auth attempts")

# Schemas
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class OrderCreate(BaseModel):
    item: str
    quantity: int = Field(gt=0)
    amount: float = Field(gt=0)

# Health & Metrics
@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.get("/readyz")
def readyz():
    return {"status": "ready"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

# Auth Endpoints
@app.post("/api/v1/auth/register", status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_user = User(email=user.email, hashed_password=hash_password(user.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"id": new_user.id, "email": new_user.email, "role": new_user.role}

@app.post("/api/v1/auth/login", response_model=TokenResponse)
def login(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        AUTH_FAILURES.inc()
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token({"sub": db_user.email, "role": db_user.role})
    return {"access_token": token, "token_type": "bearer"}

# Protected Order Endpoints
@app.post("/api/v1/orders", status_code=status.HTTP_201_CREATED)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    new_order = Order(
        user_id=current_user.id,
        item=order.item,
        quantity=order.quantity,
        amount=order.amount,
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    ORDERS_CREATED.inc()
    return {
        "order_id": new_order.id,
        "item": new_order.item,
        "quantity": new_order.quantity,
        "amount": new_order.amount,
        "status": new_order.status,
    }

@app.get("/api/v1/orders")
def list_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return db.query(Order).filter(Order.user_id == current_user.id).all()
