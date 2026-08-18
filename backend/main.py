from fastapi import FastAPI
from routes.health import router as health_router
from routes.converse import router as upload_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="My FastAPI Application",
    description="A minimalist boilerplate template",
    version="1.0.0"
)

origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,           
    allow_credentials=True,      
    allow_methods=["*"],          
    allow_headers=["*"],     
)

app.include_router(health_router)
app.include_router(upload_router)