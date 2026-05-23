import json
from google.cloud import firestore
from app.models.schemas import DashboardUpdate

class FirestoreService:
    def __init__(self):
        try:
            self.db = firestore.Client()
        except Exception:
            self.db = None
            print("WARNING: Firestore not initialized")

    def save_dashboard_update(self, update: DashboardUpdate):
        if not self.db: return
        doc_ref = self.db.collection("crowd_data").document()
        doc_ref.set(json.loads(update.model_dump_json()))

firestore_service = FirestoreService()
