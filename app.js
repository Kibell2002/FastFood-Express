const API_URL = "http://127.0.0.1:8000";
let carrito = [];
let productosData = [];

// Cambiar entre pestañas
function switchView(viewName) {
    document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
    document.querySelectorAll('nav button').forEach(b => b.classList.remove('active'));

    document.getElementById(`view-${viewName}`).classList.add('active');
    document.getElementById(`nav-${viewName}`).classList.add('active');
}

// Cargar menú desde la API (Read del CRUD de productos)
async function cargarMenu() {
    try {
        const response = await fetch(`${API_URL}/productos`);
        productosData = await response.json();
        const container = document.getElementById('productos-container');
        container.innerHTML = '';

        productosData.forEach(p => {
            container.innerHTML += `
                <div class="card">
                    <img src="${p.imagen_url}" alt="${p.nombre}">
                    <div class="card-info">
                        <h3>${p.nombre}</h3>
                        <p>${p.descripcion}</p>
                        <div class="card-meta">
                            <span class="precio">S/. ${p.precio.toFixed(2)}</span>
                            <button class="btn" onclick="agregarAlCarrito(${p.id})">Agregar</button>
                        </div>
                    </div>
                </div>
            `;
        });
    } catch (error) {
        console.error("Error cargando productos:", error);
    }
}

// Manejo del Carrito local
function agregarAlCarrito(id) {
    const producto = productosData.find(p => p.id === id);
    const existe = carrito.find(item => item.id === id);

    if (existe) {
        existe.cantidad++;
    } else {
        carrito.push({ ...producto, cantidad: 1 });
    }
    actualizarInterfazCarrito();
}

function actualizarInterfazCarrito() {
    document.getElementById('cart-count').innerText = carrito.reduce((acc, item) => acc + item.cantidad, 0);
    const container = document.getElementById('carrito-items');
    container.innerHTML = '';
    
    let total = 0;
    carrito.forEach(item => {
        const subtotal = item.precio * item.cantidad;
        total += subtotal;
        container.innerHTML += `
            <div class="item-carrito">
                <div>
                    <h4>${item.nombre} (x${item.cantidad})</h4>
                    <small style="color: var(--text-muted);">S/. ${item.precio.toFixed(2)} c/u</small>
                </div>
                <span class="precio" style="font-size: 1.1rem;">S/. ${subtotal.toFixed(2)}</span>
            </div>
        `;
    });
    document.getElementById('total-precio').innerText = `S/. ${total.toFixed(2)}`;
}

// Enviar Pedido a la API (Create del CRUD de pedidos)
async function enviarPedido(event) {
    event.preventDefault();
    if (carrito.length === 0) {
        alert("El carrito está vacío");
        return;
    }

    const payload = {
        cliente: document.getElementById('nombre').value,
        direccion: document.getElementById('direccion').value,
        telefono: document.getElementById('telefono').value,
        productos: carrito.map(item => `${item.nombre} x${item.cantidad}`).join(', '),
        total: parseFloat(document.getElementById('total-precio').innerText.replace('S/. ', ''))
    };

    try {
        const response = await fetch(`${API_URL}/pedidos`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            alert("¡Pedido realizado con éxito!");
            carrito = [];
            actualizarInterfazCarrito();
            document.getElementById('checkout-form').reset();
            switchView('inicio');
        }
    } catch (error) {
        alert("Error al procesar el pedido.");
    }
}

// Cargar Pedidos en el Panel de Administración (Read)
async function loadAdminOrders() {
    try {
        const response = await fetch(`${API_URL}/pedidos`);
        const pedidos = await response.json();
        const tbody = document.getElementById('admin-pedidos-body');
        tbody.innerHTML = '';

        pedidos.forEach(p => {
            tbody.innerHTML += `
                <tr>
                    <td>#${p.id}</td>
                    <td>${p.cliente}</td>
                    <td>${p.direccion}</td>
                    <td>${p.productos}</td>
                    <td class="precio" style="font-size:1rem;">S/. ${p.total.toFixed(2)}</td>
                    <td>
                        <select class="select-status" onchange="actualizarEstado(${p.id}, this.value)">
                            <option value="Pendiente" ${p.estado === 'Pendiente' ? 'selected' : ''}>Pendiente</option>
                            <option value="En Preparación" ${p.estado === 'En Preparación' ? 'selected' : ''}>En Preparación</option>
                            <option value="Entregado" ${p.estado === 'Entregado' ? 'selected' : ''}>Entregado</option>
                        </select>
                    </td>
                    <td>
                        <button class="btn btn-danger" onclick="eliminarPedido(${p.id})">Cancelar</button>
                    </td>
                </tr>
            `;
        });
    } catch (error) {
        console.error("Error al cargar panel de administración", error);
    }
}

// Actualizar Estado del Pedido (Update)
async function actualizarEstado(id, nuevoEstado) {
    await fetch(`${API_URL}/pedidos/${id}?estado=${nuevoEstado}`, { method: 'PUT' });
}

// Eliminar Pedido (Delete)
async function eliminarPedido(id) {
    if (confirm("¿Estás seguro de cancelar este pedido?")) {
        const response = await fetch(`${API_URL}/pedidos/${id}`, { method: 'DELETE' });
        if (response.ok) {
            loadAdminOrders();
        }
    }
}

// Inicialización
window.onload = cargarMenu;
