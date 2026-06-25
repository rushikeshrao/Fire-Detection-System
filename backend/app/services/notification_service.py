from geopy.distance import geodesic
from app.models.user_model import UserModel
from app.config import ALERT_RADIUS_KM


def find_nearby_users(latitude, longitude):

    accident_location = (latitude, longitude)

    users = UserModel.get_all()   # ✅ correct method

    nearby = []

    for user in users:

        if "latitude" not in user or "longitude" not in user:
            continue

        user_location = (user["latitude"], user["longitude"])

        distance = geodesic(user_location, accident_location).km

        if distance <= ALERT_RADIUS_KM:
            nearby.append(user["email"])

    return nearby