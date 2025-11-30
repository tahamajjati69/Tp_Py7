from datetime import datetime

class Horodatable:
    """Ajoute un horodatage lors d'une action."""
    def horodatage(self):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[LOG] Action à {stamp}")
        return stamp
