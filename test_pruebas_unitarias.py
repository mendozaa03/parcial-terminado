import pytest
import random
from unittest.mock import patch, MagicMock



# Test para Transaccion
def test_transaccion_valida():
    from transacciones import Transaccion
    tx = Transaccion("compra", 1, "BTC", 1.5, 50000)
    assert tx.total_usd() == 75000.0

def test_transaccion_cantidad_negativa():
    from transacciones import Transaccion
    with pytest.raises(ValueError):
        Transaccion("compra", 1, "BTC", -1, 50000)

def test_transaccion_precio_negativo():
    from transacciones import Transaccion
    with pytest.raises(ValueError):
        Transaccion("compra", 1, "BTC", 1, -50000)

# Test para Usuario
def test_usuario_creacion():
    from usuario import Usuario
    user = Usuario(1, "Test", 1000, 4000000)
    assert user.saldo_usd == 1000
    assert user.nombre == "Test"

def test_usuario_saldo_negativo():
    from usuario import Usuario
    with pytest.raises(ValueError):
        Usuario(1, "Test", -1000, 0)

def test_agregar_activo():
    from usuario import Usuario
    user = Usuario(1, "Test", 1000, 4000000)
    user.agregar_activo("BTC", 1.5)
    assert user.portafolio["BTC"] == 1.5

def test_quitar_activo_insuficiente():
    from usuario import Usuario
    user = Usuario(1, "Test", 1000, 4000000)
    user.agregar_activo("BTC", 1.0)
    with pytest.raises(ValueError):
        user.quitar_activo("BTC", 2.0)

# Test para LibroOrdenes
def test_libro_ordenes():
    from libroOrdenes import LibroOrdenes
    from transacciones import Transaccion
    
    libro = LibroOrdenes()
    tx = Transaccion("compra", 1, "BTC", 1, 50000)
    
    libro.encolar(tx)
    tx_out = libro.desencolar()
    
    assert tx == tx_out

def test_libro_ordenes_vacio():
    from libroOrdenes import LibroOrdenes
    libro = LibroOrdenes()
    assert libro.desencolar() is None

# Test para Stack
def test_stack_push_pop():
    from stack import Stack
    s = Stack()
    s.push("test")
    assert s.pop() == "test"
    assert s.is_empty()

def test_stack_pop_vacio():
    from stack import Stack
    s = Stack()
    # Tu stack devuelve un mensaje sin tildes
    assert s.pop() == "La pila esta vacia"

# Test para Criptomoneda
def test_criptomoneda_fluctuar():
    from Criptomonedas import Criptomoneda
    crypto = Criptomoneda(1, "BTC", "Bitcoin", 50000)
    precio_original = crypto.precio_usd
    
    # Ejecutar fluctuación
    crypto.fluctuar()  # No devuelve nada, solo modifica el precio
    
    # El precio debe ser positivo después de la fluctuación
    assert crypto.precio_usd > 0
    # Tu función devuelve int, no float, así que probamos por int o float
    assert isinstance(crypto.precio_usd, (int, float))

# Test para ProcesadorTransacciones
def test_procesador_validar_compra():
    from procesadorTx import ProcesadorTransacciones
    from usuario import Usuario
    from transacciones import Transaccion
    
    usuarios = {1: Usuario(1, "Test", 100000, 0)}
    procesador = ProcesadorTransacciones(usuarios, [])
    
    # Transacción válida
    tx_valida = Transaccion("compra", 1, "BTC", 1, 50000)
    assert procesador.validar(tx_valida) == True
    
    # Transacción inválida (fondos insuficientes)
    tx_invalida = Transaccion("compra", 1, "BTC", 10, 50000)
    assert procesador.validar(tx_invalida) == False

def test_procesador_validar_venta():
    from procesadorTx import ProcesadorTransacciones
    from usuario import Usuario
    from transacciones import Transaccion
    
    usuarios = {1: Usuario(1, "Test", 100000, 0)}
    usuarios[1].agregar_activo("BTC", 2.0)
    
    procesador = ProcesadorTransacciones(usuarios, [])
    
    # Transacción válida
    tx_valida = Transaccion("venta", 1, "BTC", 1, 50000)
    assert procesador.validar(tx_valida) == True
    
    # Transacción inválida (activos insuficientes)
    tx_invalida = Transaccion("venta", 1, "BTC", 5, 50000)
    assert procesador.validar(tx_invalida) == False