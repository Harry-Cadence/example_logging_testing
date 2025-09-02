import logging
import random
from datetime import datetime

logging.basicConfig(
    format="%(asctime)s - DEMO - %(message)s",
    level=logging.INFO,
)

messages = [
    "Created driver Alice (Username: 1234)",
    "Assigned driver Bob to Truck-9",
    "Found 0 drivers needing update",
    "Created driver Charlie (Username: 5678)",
    "Assigned driver Diana to Truck-12",
]

# Log a random event each run
event = random.choice(messages)
logging.info(event)

# Add timestamped marker for clarity
logging.info(f"Run completed at {datetime.utcnow()} UTC")

