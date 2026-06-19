from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI(title="FastFood Express API", version="1.1")

# Permitir solicitudes desde el Frontend local
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelos de Datos (Schemas)
class PedidoCreate(BaseModel):
    cliente: str
    direccion: str
    telefono: str
    productos: str
    total: float

class Pedido(PedidoCreate):
    id: int
    estado: str = "Pendiente"

class Producto(BaseModel):
    id: int
    nombre: str
    descripcion: str
    precio: float
    imagen_url: str

# Base de datos en memoria con los 13 tipos de comida rápida solicitados
PRODUCTOS_DB = [
    Producto(
        id=1, 
        nombre="Hamburguesa Suprema", 
        descripcion="Carne Angus de 200g, queso cheddar derretido, tocino crujiente, lechuga y tomate frescos.", 
        precio=18.90, 
        imagen_url="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?q=80&w=500"
    ),
    Producto(
        id=2, 
        nombre="Hot Dog Clásico", 
        descripcion="Salchicha de frankfurt gigante en pan artesanal, acompañado de papas al hilo y cremas al gusto.", 
        precio=10.50, 
        imagen_url="https://images.unsplash.com/photo-1619740455993-9e612b1af08a?q=80&w=500"
    ),
    Producto(
        id=3, 
        nombre="Papas Fritas Familiares", 
        descripcion="Porción grande de papas cortadas a mano, fritas al punto exacto de crocancia y sazonadas con sal de mar.", 
        precio=12.00, 
        imagen_url="https://images.unsplash.com/photo-1573080496219-bb080dd4f877?q=80&w=500"
    ),
    Producto(
        id=4, 
        nombre="Salchipapa Especial", 
        descripcion="Cama de papas fritas doradas con abundante salchicha ahumada troceada, huevo frito y todas las cremas.", 
        precio=16.50, 
        imagen_url="https://images.unsplash.com/photo-1518013431117-eb1465fa5752?w=500"
    ),
    Producto(
        id=5, 
        nombre="Sándwich de Pollo Deshilachado", 
        descripcion="Pechuga de pollo jugosa deshilachada, mayonesa de la casa, apio picado y lechuga en pan tierno.", 
        precio=11.90, 
        imagen_url="https://images.unsplash.com/photo-1509722747041-616f39b57569?q=80&w=500"
    ),
    Producto(
        id=6, 
        nombre="Pollo Broaster Crujiente", 
        descripcion="2 piezas de pollo tierno marinadas en especias secretas, rebozadas y fritas para una cubierta mega crocante.", 
        precio=17.00, 
        imagen_url="https://images.unsplash.com/photo-1626082927389-6cd097cdc6ec?q=80&w=500"
    ),
    Producto(
        id=7, 
        nombre="Nuggets de Pollo x10", 
        descripcion="10 crujientes bocadillos de pechuga de pollo, acompañados de salsa BBQ o miel mostaza.", 
        precio=13.50, 
        imagen_url="https://images.unsplash.com/photo-1562967914-608f82629710?q=80&w=500"
    ),
    Producto(
        id=8, 
        nombre="Tacos Mexicanos de Carne", 
        descripcion="3 tortillas de maíz rellenas de carne molida sazonada, pico de gallo fresca, guacamole y queso.", 
        precio=15.00, 
        imagen_url="https://images.unsplash.com/photo-1551504734-5ee1c4a1479b?q=80&w=500"
    ),
    Producto(
        id=9, 
        nombre="Porción de Pizza Pepperoni", 
        descripcion="Rebanada grande de pizza con abundante queso mozzarella derretido y rodajas de pepperoni italiano.", 
        precio=8.50, 
        imagen_url="https://images.unsplash.com/photo-1513104890138-7c749659a591?q=80&w=500"
    ),
    Producto(
        id=10, 
        nombre="Empanada de Carne Casera", 
        descripcion="Masa hojaldrada horneada rellena de carne picada sazonada, cebolla, huevo duro y aceituna.", 
        precio=6.00, 
        imagen_url="https://images.unsplash.com/photo-1554679665-f5537f187268?q=80&w=500"
    ),
    Producto(
        id=11, 
        nombre="Churros con Manjar Blanco", 
        descripcion="3 churros españoles dorados y crujientes, espolvoreados con azúcar y canela, rellenos de dulce de leche.", 
        precio=9.00, 
        imagen_url="https://www.pexels.com/photo/churros-with-chocolate-and-dulce-de-leche-dips-9501467/?utm_source=chatgpt.com"
    ),
    Producto(
        id=12, 
        nombre="Bebida Gaseosa Personal", 
        descripcion="Botella helada de 500ml a elección (Inca Kola, Coca Cola, etc.) para acompañar tu combo.", 
        precio=4.50, 
        imagen_url="https://images.unsplash.com/photo-1622483767028-3f66f32aef97?q=80&w=500"
    ),
    Producto(
        id=13, 
        nombre="Jugo Natural de Fruta", 
        descripcion="Vaso grande de jugo de fruta de la estación (fresa, papaya o mango) o agua mineral embotellada.", 
        precio=5.50, 
        imagen_url="https://images.unsplash.com/photo-1622597467836-f3285f2131b8?w=500"
    )
]

PEDIDOS_DB = []
id_pedido_counter = 1

# --- ENDPOINTS CRUD DE PRODUCTOS ---
@app.get("/productos", response_model=List[Producto])
def obtener_productos():
    """R - Obtener la lista completa de productos disponibles"""
    return PRODUCTOS_DB

# --- ENDPOINTS CRUD DE PEDIDOS ---
@app.post("/pedidos", response_model=Pedido)
def crear_pedido(pedido_in: PedidoCreate):
    """C - Registrar un nuevo pedido en el sistema"""
    global id_pedido_counter
    nuevo_pedido = Pedido(
        id=id_pedido_counter,
        cliente=pedido_in.cliente,
        direccion=pedido_in.direccion,
        telefono=pedido_in.telefono,
        productos=pedido_in.productos,
        total=pedido_in.total
    )
    PEDIDOS_DB.append(nuevo_pedido)
    id_pedido_counter += 1
    return nuevo_pedido

@app.get("/pedidos", response_model=List[Pedido])
def listar_pedidos():
    """R - Obtener el historial completo de pedidos (Admin)"""
    return PEDIDOS_DB

@app.put("/pedidos/{pedido_id}", response_model=Pedido)
def actualizar_estado_pedido(pedido_id: int, estado: str):
    """U - Modificar el estado del flujo del pedido"""
    for p in PEDIDOS_DB:
        if p.id == pedido_id:
            p.estado = estado
            return p
    raise HTTPException(status_code=404, detail="Pedido no encontrado")

@app.delete("/pedidos/{pedido_id}")
def eliminar_pedido(pedido_id: int):
    """D - Remover un pedido por cancelación"""
    global PEDIDOS_DB
    for p in PEDIDOS_DB:
        if p.id == pedido_id:
            PEDIDOS_DB = [pedido for pedido in PEDIDOS_DB if pedido.id != pedido_id]
            return {"status": "success", "message": f"Pedido #{pedido_id} eliminado"}
    raise HTTPException(status_code=404, detail="Pedido no encontrado")