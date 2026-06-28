import os
import json
from typing import List, Dict, Any
from src.utils.logger import logger

class JSONChatMemoryManager:
    """
    A persistent session-based memory manager that reads and writes 
    chat histories into a localized JSON database storage matrix.
    """
    def __init__(self, storage_path: str = "local_storage/chat_history.json"):
        self.storage_path = storage_path
        self._ensure_storage_exists()

    def _ensure_storage_exists(self):
        """Creates the localized file and directory structures if missing."""
        dir_name = os.path.dirname(self.storage_path)
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name)
            logger.info(f"Created memory database storage directory: {dir_name}")
            
        if not os.path.exists(self.storage_path):
            with open(self.storage_path, "w", encoding="utf-8") as f:
                json.dump({}, f)
            logger.info(f"Initialized blank memory database cluster at: {self.storage_path}")

    def _read_db(self) -> Dict[str, List[Dict[str, Any]]]:
        """Helper method to parse the current state of the database."""
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to read chat memory database: {str(e)}")
            return {}

    def _write_db(self, data: Dict[str, List[Dict[str, Any]]]):
        """Helper method to flush internal memory states to raw physical file."""
        try:
            with open(self.storage_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            logger.error(f"Failed to commit memory buffer to database file: {str(e)}")

    def get_session_history(self, session_id: str) -> List[Dict[str, Any]]:
        """Retrieves past chat interaction logs mapped to a specific user Session ID."""
        db = self._read_db()
        history = db.get(session_id, [])
        logger.info(f"Retrieved {len(history)} past messages for Session ID: {session_id}")
        return history

    def add_message_to_session(self, session_id: str, role: str, content: str):
        """Appends a new conversation piece (human or system) directly into persistent memory states."""
        db = self._read_db()
        if session_id not in db:
            db[session_id] = []
            
        db[session_id].append({
            "role": role,
            "content": content
        })
        self._write_db(db)
        logger.info(f"Successfully committed new '{role}' interaction state into Session ID: {session_id}")