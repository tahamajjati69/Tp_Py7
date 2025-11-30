import json

class Serializable:
    """Permet de convertir l'objet en JSON et vice versa."""
    
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False, indent=4)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))
