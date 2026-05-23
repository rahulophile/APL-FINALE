from typing import Dict, Any

class PrivacyService:
    def __init__(self, db=None):
        self.db = db
        
    def export_user_data(self, uid: str) -> Dict[str, Any]:
        if not self.db: return {"uid": uid, "status": "no_db"}
        consents = self.db.collection("user_consents").document(uid).get()
        consents_data = consents.to_dict() if consents.exists else {}
        
        # In a real setup, handle large streams carefully
        logs = [doc.to_dict() for doc in self.db.collection("audit_logs").where("user_id", "==", uid).stream()]
        return {
            "uid": uid,
            "consents": consents_data,
            "audit_logs": logs
        }
        
    def delete_user_data(self, uid: str) -> bool:
        if not self.db: return False
        self.db.collection("user_consents").document(uid).delete()
        # For GDPR Right to Erasure, PII should be scrubbed from immutable logs
        return True

privacy_service = PrivacyService()
