import usuario
from logger import setup_simple_logger

logger = setup_simple_logger()

class ProcesadorTransacciones:
    def __init__(self, usuarios, criptos):
        self.usuarios = usuarios
        self.criptos = criptos
        self.transaccionFallidas = []

    def procesar(self, libro):
        exitosas = 0
        while libro.cola:
            transaccion = libro.desencolar()
            try:
                if self.validar(transaccion):
                    self.aplicar(transaccion)
                    self.usuarios[transaccion.usuario_id].agregar_historial(transaccion)
                    exitosas += 1
                    logger.info(f"Transaccion exitosa: {transaccion.tipo} {transaccion.simbolo}")
                else:
                    logger.warning(f"Transaccion invalida: fondos insuficientes")
                    self.transaccionFallidas.append(transaccion)
            except Exception as e:
                logger.error(f"Error procesando transaccion: {e}")
                self.transaccionFallidas.append(transaccion)
        
        logger.info(f"Procesadas {exitosas} transacciones exitosas, {len(self.transaccionFallidas)} fallidas")

    def validar(self, transaccion):
        try:
            usuario = self.usuarios[transaccion.usuario_id]
            if transaccion.tipo == "compra":
                return usuario.saldo_usd >= transaccion.total_usd()
            elif transaccion.tipo == "venta":
                return usuario.portafolio.get(transaccion.simbolo, 0) >= transaccion.cantidad
            return False
        except Exception as e:
            logger.error(f"Error validando transaccion: {e}")
            return False

    def aplicar(self, transaccion):
        usuario = self.usuarios[transaccion.usuario_id]
        if transaccion.tipo == "compra":
            usuario.saldo_usd -= transaccion.total_usd()
            usuario.agregar_activo(transaccion.simbolo, transaccion.cantidad)
        elif transaccion.tipo == "venta":
            usuario.saldo_usd += transaccion.total_usd()
            usuario.quitar_activo(transaccion.simbolo, transaccion.cantidad)

        

    

    