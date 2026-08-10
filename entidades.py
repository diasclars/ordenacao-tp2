import struct

class Pokemon:
    FORMATO = "i24si" 
    TAMANHO_REGISTRO = struct.calcsize(FORMATO)

    def __init__(self, id, nome, poder):
        self.id = id
        self.nome = nome
        self.poder = poder

    def to_bytes(self):
        nome_bytes = self.nome.encode('utf-8')[:24].ljust(24, b'\x00')
        return struct.pack(self.FORMATO, self.id, nome_bytes, self.poder)

    @classmethod
    def from_bytes(cls, dados_bytes):
        if not dados_bytes or len(dados_bytes) < cls.TAMANHO_REGISTRO:
            return None
        id, nome_bytes, poder = struct.unpack(cls.FORMATO, dados_bytes)
        nome = nome_bytes.decode('utf-8').strip('\x00')
        return cls(id, nome, poder)

    def __lt__(self, outro):
        return self.id < outro.id

    def __repr__(self):
        return f"Pokemon(ID: {self.id}, Nome: {self.nome}, Poder: {self.poder})"