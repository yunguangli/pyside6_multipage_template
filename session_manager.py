class SessionManager:
    """
    A simple class to manage global session data (User ID, Settings, etc.).
    We use class-level variables to keep data static across instances.
    """
    _session_data = {}

    @classmethod
    def set(cls, key, value):
        """Store a value in the session."""
        cls._session_data[key] = value
        print(f">>> [Session] Saved: {key} = {value}")

    @classmethod
    def get(cls, key, default=None):
        """Retrieve a value from the session."""
        return cls._session_data.get(key, default)

    @classmethod
    def clear(cls):
        """Clear all session data (e.g., on logout)."""
        cls._session_data.clear()
        print(">>> [Session] Cleared all data.")