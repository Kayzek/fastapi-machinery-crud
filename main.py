from fastapi import FastAPI
from app.presentation.routes import (
    router_equipments, router_maintenances, router_operators, 
    router_assignments, router_rentals, router_inspections, router_spare_parts
)

app = FastAPI(
    title="Machinery Management API",
    description="""
    RESTful API implemented with Clean Architecture & SOLID principles.
    Allows managing the complete lifecycle of heavy machinery.
    """,
    version="1.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Include all entity routers
app.include_router(router_equipments)
app.include_router(router_maintenances)
app.include_router(router_operators)
app.include_router(router_assignments)
app.include_router(router_rentals)
app.include_router(router_inspections)
app.include_router(router_spare_parts)

@app.get("/", tags=["Health"])
def root():
    """API health status."""
    return {"message": "Machinery Management API is running correctly."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
