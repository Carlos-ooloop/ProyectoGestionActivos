import uuid


class AssetCodeGenerator:
    def generate(self)-> str:
        code = str(uuid.uuid4()).replace("-","")[:8]
        return f"AST - {code.upper()}"