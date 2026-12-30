"""Picks which writer-prompt module the card pipeline and checks use.

CARD_PROMPT=v2 selects card_prompt_v2; anything else (default) keeps generate_card_text (v1).
Both expose the same names: PROMPT, TAXONOMY, SCHEMA, CATEGORIES, off_list, trim_record, ...
"""
import importlib
import os

g = importlib.import_module("card_prompt_v2" if os.environ.get("CARD_PROMPT") == "v2" else "generate_card_text")
