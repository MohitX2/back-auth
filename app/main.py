from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .db.database import engine, Base
from .api.routes.auth import router as auth_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Auth API",
    description="FastAPI Authentication Backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api/v1")


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.on_event("startup")
async def startup_event():
    print("\n" + "="*50)
    print("🚀 Server Started Successfully!")
    print("="*50)
    print("📍 Local URL:    http://localhost:8000")
    print("📍 API Docs:     http://localhost:8000/docs")
    print("📍 ReDoc:        http://localhost:8000/redoc")
    print("="*50)
    print("📌 REGISTERED ROUTES:")
    print("-"*50)
    for route in app.routes:
        if hasattr(route, "path"):
            methods = getattr(route, "methods", None)
            if methods:
                methods_str = ", ".join(methods)
                print(f"  {methods_str: <25} {route.path}")
            else:
                print(f"  {'--': <25} {route.path}")
    print("="*50 + "\n")
