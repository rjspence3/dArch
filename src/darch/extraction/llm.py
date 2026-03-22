import os
import json
import logging
from typing import Optional, Dict, Any
from openai import OpenAI, OpenAIError
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

from darch.config import load_config
from darch.extraction.prompts import EXTRACTION_SYSTEM_PROMPT

logger = logging.getLogger(__name__)

class LLMClient:
    def __init__(self):
        self.config = load_config()
        self.api_key = os.environ.get("OPENAI_API_KEY")
        if not self.api_key:
             # Just warn, don't crash until usage? Or crash?
             # Better to crash early if expected to work.
             logger.warning("OPENAI_API_KEY not set. Extraction will fail.")
        
        self.client = OpenAI(api_key=self.api_key)

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=2, min=1, max=60),
        retry=retry_if_exception_type((OpenAIError)) # broad catch for now, narrow later
    )
    def extract_decision(self, prompt: str) -> Optional[Dict[str, Any]]:
        """Call LLM to extract decision from prompt."""
        if not self.api_key:
             raise ValueError("OPENAI_API_KEY not set.")

        try:
            response = self.client.chat.completions.create(
                model=self.config.extraction.model,
                messages=[
                    {"role": "system", "content": EXTRACTION_SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                response_format={ "type": "json_object" }, # JSON mode
                temperature=self.config.extraction.temperature,
                max_tokens=self.config.extraction.max_tokens
            )
            
            content = response.choices[0].message.content
            if not content:
                print("DEBUG: No content in response")
                return None
            
            data = json.loads(content)
            return data

        except Exception as e:
            logger.error(f"LLM Extraction failed: {e}")
            raise
