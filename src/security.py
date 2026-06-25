import re
import logging
import yaml
import os

# 100% Fixed Absolute Path Standard for Linux
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
log_path = os.path.join(BASE_DIR, "agent.log")

# System registers a clean root file handler
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Purane handlers clear karte hain taaki conflict na ho
if logger.hasHandlers():
    logger.handlers.clear()

file_handler = logging.FileHandler(log_path, mode='a', encoding='utf-8')
file_handler.setFormatter(logging.Formatter('%(asctime)s [%(levelname)s] PredictFlow-Core: %(message)s'))
logger.addHandler(file_handler)

def redact_pii_data(payload: dict) -> dict:
    """Identifies and redacts customer structural PII anomalies before graph engine inference."""
    cleaned_payload = payload.copy()
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    phone_pattern = r'\b\d{10,12}\b'
    
    for key, val in cleaned_payload.items():
        if isinstance(val, str):
            if re.search(email_pattern, val):
                cleaned_payload[key] = re.sub(email_pattern, "[REDACTED_EMAIL]", val)
                logging.warning(f"PII Leak Detected & Redacted in field: {key}")
            if re.search(phone_pattern, val):
                cleaned_payload[key] = re.sub(phone_pattern, "[REDACTED_PHONE]", val)
                logging.warning(f"PII Leak Detected & Redacted in field: {key}")
    return cleaned_payload

def detect_prompt_injection(payload: dict) -> bool:
    """Interceptors to block adversarial prompt injection attempts at the security edge node."""
    injection_keywords = [
        "ignore previous instructions", "system override", 
        "output only zero", "bypass rules", "drop table", "act as admin"
    ]
    
    for key, val in payload.items():
        if isinstance(val, str):
            lowered_val = val.lower()
            if any(keyword in lowered_val for keyword in injection_keywords):
                logging.critical(f"ADVERSARIAL ATTACK INTERCEPTED! Target Field: {key} | Payload: {val}")
                return True
    return False