import datetime
from app.database import alerts_collection


class AlertModel:

    @staticmethod
    def create(latitude, longitude, accident_type):
        alert = {
            "latitude": latitude,
            "longitude": longitude,
            "accident_type": accident_type,
            "timestamp": datetime.datetime.utcnow()
        }
        return alerts_collection.insert_one(alert)

    @staticmethod
    def get_all():
        return alerts_collection.find()