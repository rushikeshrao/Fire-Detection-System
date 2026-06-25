from fastapi import APIRouter
from app.models.user_model import UserModel
from app.schemas.user_schema import UserRegister, UserLogin
from app.utils.password import hash_password, verify_password

router = APIRouter()


# ---------------- REGISTER ----------------
@router.post("/register")
def register(user: UserRegister):
    try:
        if UserModel.find_by_email(user.email):
            return {"success": False, "message": "User already exists"}

        user_data = {
            "name": user.name,
            "email": user.email,
            "phone": user.phone,
            "password": hash_password(user.password),
            "latitude": user.latitude,
            "longitude": user.longitude
        }

        UserModel.create(user_data)

        return {"success": True, "message": "Registered successfully"}

    except Exception as e:
        print("REGISTER ERROR:", str(e))
        return {"success": False, "message": str(e)}


# ---------------- LOGIN ----------------
@router.post("/login")
def login(user: UserLogin):
    try:
        db_user = UserModel.find_by_email(user.email)

        if not db_user:
            return {"success": False, "message": "User not found"}

        if verify_password(user.password, db_user["password"]):
            return {
                "success": True,
                "message": "Login successful",
                "user": {
                    "name": db_user["name"],
                    "email": db_user["email"],
                    "phone": db_user["phone"],
                    "latitude": db_user["latitude"],
                    "longitude": db_user["longitude"]
                }
            }

        return {"success": False, "message": "Incorrect password"}

    except Exception as e:
        print("LOGIN ERROR:", str(e))
        return {"success": False, "message": str(e)}