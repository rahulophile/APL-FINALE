from app.models.schemas import AgentActionLog
import json
import logging
import sys

# Structured JSON logging for Cloud Logging
logger = logging.getLogger("crowdshield_audit")
logger.setLevel(logging.INFO)
if not logger.handlers:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter('%(message)s'))
    logger.addHandler(handler)

class AuditService:
    @staticmethod
    def log_action(log: AgentActionLog, level: str = "INFO"):
        log_data = {
            "timestamp": log.timestamp.isoformat(),
            "agent_name": log.agent_name,
            "action_type": log.action_type,
            "input_data": log.input_data,
            "output_data": log.output_data,
            "user_id": log.user_id,
            "ip_address": log.ip_address,
            "severity": level,
            "log_type": "audit_trail"
        }
        logger.info(json.dumps(log_data))

audit_service = AuditService()
