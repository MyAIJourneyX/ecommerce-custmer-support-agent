import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:  # Lets the business-rule tests run without dependencies
    pass

MODEL = os.getenv("MODEL", "anthropic:claude-sonnet-5-6")
MAX_REFUND = float(os.getenv("MAX_REFUND", "200"))
