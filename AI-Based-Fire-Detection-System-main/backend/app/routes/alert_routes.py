from fastapi import APIRouter
from app.schemas.alert_schema import AlertCreate
from app.models.alert_model import AlertModel
from app.services.notification_service import find_nearby_users

router = APIRouter()

# 🔥 CREATE ALERT
@router.post("/create-alert")
def create_alert(alert: AlertCreate):

    try:
        print("Received alert:", alert)

        AlertModel.create(
            alert.latitude,
            alert.longitude,
            alert.accident_type
        )

        nearby = find_nearby_users(
            alert.latitude,
            alert.longitude
        )

        return {
            "success": True,
            "users_notified": nearby
        }

    except Exception as e:
        print("ERROR OCCURRED:", e)
        return {"success": False, "error": str(e)}


# 🔥 GET ONLY LATEST ALERT
@router.get("/alerts")
def get_alerts():
    alerts = list(
        AlertModel.get_all().sort("timestamp", -1).limit(1)
    )

    for alert in alerts:
        alert["_id"] = str(alert["_id"])

    return alerts