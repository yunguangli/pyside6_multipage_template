class DatabaseSingleton:
    """
    A Singleton class to simulate a Database or API connection.
    Only one instance will ever exist during the app lifecycle.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print(">>> [Singleton] Initializing new Database Connection...")
            cls._instance = super(DatabaseSingleton, cls).__new__(cls)
            # Simulate a connection ID or configuration
            cls._instance.connection_id = "CONN-X95-OPEN"
            cls._instance.connected = True
        else:
            print(">>> [Singleton] Returning existing Database Connection.")
        return cls._instance

    def execute_query(self, query):
        """Simulates sending a query to the DB or API."""
        return f"Query '{query}' executed via {self.connection_id}"