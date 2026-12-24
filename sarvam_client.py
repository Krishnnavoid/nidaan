"""
Sarvam AI Client for Nidaan (निदान) AI Tutor.
Handles chat completions, Indian-language prompts, and API interaction.

Security:
- Never logs, prints, or exposes the SARVAM_API_KEY.
- Reads exclusively from environment variables populated via python-dotenv.
"""

import os
from typing import List, Dict, Optional, Any
import requests
from dotenv import load_dotenv, find_dotenv

# Load .env searching upward from current working directory
load_dotenv(find_dotenv(usecwd=True))

# Also load from sarvam.evm (user's preferred key file) — checks same dir and parent dirs
_evm_path = find_dotenv(filename="sarvam.evm", usecwd=True)
if _evm_path:
    load_dotenv(_evm_path, override=False)

SARVAM_CHAT_URL = "https://api.sarvam.ai/v2/chat/completions"
DEFAULT_CHAT_MODEL = "sarvam-105b-conversations"


def get_api_key() -> Optional[str]:
    """
    Retrieve Sarvam API key safely.
    Returns None if key is not found or empty.
    """
    key = os.getenv("SARVAM_API_KEY")
    if not key or key.strip() == "" or key.strip() == "your_key_here":
        return None
    return key.strip()


def chat_completion(
    messages: List[Dict[str, str]],
    model: str = DEFAULT_CHAT_MODEL,
    temperature: float = 0.3,
