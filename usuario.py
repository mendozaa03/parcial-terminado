from stack import Stack
from logger import setup_simple_logger

logger = setup_simple_logger()

class Usuario:
    def __init__(self, id, nombre, saldo_usd, saldoCop):
        if saldo_usd < 0:
            raise ValueError("Saldo no puede ser negativo")
        
        self.id = id
        self.nombre = nombre
        self.saldo_usd = saldo_usd
        self.portafolio = {}
        self.historial = Stack()
        self.saldoCop = saldoCop

    def agregar_activo(self, simbolo, cantidad):
        try:
            self.portafolio[simbolo] = round(self.portafolio.get(simbolo, 0) + cantidad, 8)
            logger.info(f"Usuario {self.nombre}: +{cantidad} {simbolo}")
        except Exception as e:
            logger.error(f"Error agregando activo: {e}")

    def quitar_activo(self, simbolo, cantidad):
        try:
            if simbolo not in self.portafolio or self.portafolio[simbolo] < cantidad:
                raise ValueError(f"Fondos insuficientes de {simbolo}")
            
            self.portafolio[simbolo] -= cantidad
            if self.portafolio[simbolo] <= 0:
                del self.portafolio[simbolo]
            logger.info(f"Usuario {self.nombre}: -{cantidad} {simbolo}")
        except Exception as e:
            logger.error(f"Error quitando activo: {e}")
            raise

    def agregar_historial(self, transaccion):
        self.historial.push(transaccion)

    def __str__(self):
        return f"Usuario: {self.nombre}, Saldo USD: {self.saldo_usd}, Portafolio: {self.portafolio}"