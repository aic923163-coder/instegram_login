
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

class UserRegister(BaseModel):
    name: str
    email: EmailStr


@app.post("/register")
def register(user: UserRegister):
    try:
        response = supabase.table("profiles").insert({
            "name": user.name,
            "email": user.email
        }).execute()

        return {
            "message": "User registered successfully",
            "data": response.data
        }

    except Exception as e:
        print("DATABASE ERROR:", repr(e))
        raise HTTPException(
            status_code=400,
            detail="Unable to save user"
        )
