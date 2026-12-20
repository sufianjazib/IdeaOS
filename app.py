from __future__ import annotations

import io
import json
import os
import re
import time
import random
from datetime import datetime, timezone
from typing import Any, Optional

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import requests
import streamlit as st
from openai import OpenAI, RateLimitError, APIStatusError, APIConnectionError
from pydantic import BaseModel, Field, ValidationError, field_validator

# ----------------------------- App configuration -----------------------------
st.set_page_config(
    page_title="IdeaOS | Venture Intelligence",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="expanded",
)

APP_VERSION = "1.0.0"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "openai/gpt-oss-120b",
]
GEMINI_DEFAULT_MODEL = "gemini-3.8-flash"

WEIGHTS = {
    "pain_urgency_wtp": 0.20,
    "founder_fit_moat": 0.20,
}

}
