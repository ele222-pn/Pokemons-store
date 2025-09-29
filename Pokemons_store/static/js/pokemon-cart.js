// Sistema de Carrito de Compras Pokémon
class PokemonCart {
    constructor() {
        this.items = [];
        this.total = 0;
        this.init();
    }

    init() {
        this.createCartUI();
        this.loadFromStorage();
        this.updateCartDisplay();
    }

    createCartUI() {
        // Crear el botón flotante del carrito
        const cartButton = document.createElement('div');
        cartButton.id = 'cart-button';
        cartButton.innerHTML = `
            <i class="fa-solid fa-shopping-cart"></i>
            <span id="cart-count">0</span>
        `;
        cartButton.style.cssText = `
            position: fixed;
            bottom: 30px;
            right: 30px;
            width: 70px;
            height: 70px;
            background: linear-gradient(135deg, var(--pokemon-blue), var(--pokemon-purple));
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 1.5rem;
            cursor: pointer;
            box-shadow: 0 10px 30px rgba(59, 130, 246, 0.4);
            z-index: 1000;
            transition: all 0.3s ease;
            border: 3px solid var(--pokemon-yellow);
        `;

        // Crear el modal del carrito
        const cartModal = document.createElement('div');
        cartModal.id = 'cart-modal';
        cartModal.innerHTML = `
            <div class="cart-overlay"></div>
            <div class="cart-content">
                <div class="cart-header">
                    <h3><i class="fa-solid fa-pokeball" style="margin-right: 10px;"></i>Mi Carrito Pokémon</h3>
                    <button class="cart-close">&times;</button>
                </div>
                <div class="cart-items" id="cart-items">
                    <!-- Items del carrito se insertarán aquí -->
                </div>
                <div class="cart-footer">
                    <div class="cart-total">
                        <strong>Total: $<span id="cart-total">0</span></strong>
                    </div>
                    <div class="cart-actions">
                        <button class="btn-clear">Limpiar Carrito</button>
                        <button class="btn-checkout">Finalizar Compra</button>
                    </div>
                </div>
            </div>
        `;

        // Agregar estilos
        const cartStyles = document.createElement('style');
        cartStyles.textContent = `
            #cart-button:hover {
                transform: scale(1.1);
                box-shadow: 0 15px 40px rgba(59, 130, 246, 0.6);
            }

            #cart-modal {
                position: fixed;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                z-index: 2000;
                display: none;
            }

            .cart-overlay {
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: rgba(0, 0, 0, 0.7);
                backdrop-filter: blur(5px);
            }

            .cart-content {
                position: absolute;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                background: white;
                border-radius: 20px;
                width: 90%;
                max-width: 600px;
                max-height: 80vh;
                overflow: hidden;
                box-shadow: 0 30px 60px rgba(0, 0, 0, 0.5);
                border: 3px solid var(--pokemon-yellow);
            }

            .cart-header {
                background: linear-gradient(135deg, var(--pokemon-blue), var(--pokemon-purple));
                color: white;
                padding: 20px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }

            .cart-header h3 {
                margin: 0;
                font-family: 'Press Start 2P', cursive;
                font-size: 1.2rem;
            }

            .cart-close {
                background: none;
                border: none;
                color: white;
                font-size: 2rem;
                cursor: pointer;
                padding: 0;
                width: 40px;
                height: 40px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                transition: all 0.3s ease;
            }

            .cart-close:hover {
                background: rgba(255, 255, 255, 0.2);
                transform: scale(1.1);
            }

            .cart-items {
                max-height: 400px;
                overflow-y: auto;
                padding: 20px;
            }

            .cart-item {
                display: flex;
                align-items: center;
                padding: 15px;
                border-bottom: 1px solid #eee;
                transition: all 0.3s ease;
            }

            .cart-item:hover {
                background: #f8f9fa;
                transform: translateX(5px);
            }

            .cart-item-image {
                width: 60px;
                height: 60px;
                border-radius: 10px;
                margin-right: 15px;
                object-fit: cover;
            }

            .cart-item-info {
                flex: 1;
            }

            .cart-item-name {
                font-weight: bold;
                color: var(--pokemon-dark);
                margin-bottom: 5px;
            }

            .cart-item-price {
                color: var(--pokemon-green);
                font-weight: 600;
            }

            .cart-item-quantity {
                display: flex;
                align-items: center;
                gap: 10px;
                margin: 0 15px;
            }

            .quantity-btn {
                width: 30px;
                height: 30px;
                border: none;
                border-radius: 50%;
                background: var(--pokemon-blue);
                color: white;
                cursor: pointer;
                display: flex;
                align-items: center;
                justify-content: center;
                transition: all 0.3s ease;
            }

            .quantity-btn:hover {
                background: var(--pokemon-purple);
                transform: scale(1.1);
            }

            .quantity-input {
                width: 50px;
                text-align: center;
                border: 2px solid var(--pokemon-blue);
                border-radius: 5px;
                padding: 5px;
            }

            .cart-item-remove {
                background: var(--pokemon-red);
                color: white;
                border: none;
                border-radius: 50%;
                width: 35px;
                height: 35px;
                cursor: pointer;
                display: flex;
                align-items: center;
                justify-content: center;
                transition: all 0.3s ease;
            }

            .cart-item-remove:hover {
                background: #DC2626;
                transform: scale(1.1);
            }

            .cart-footer {
                background: #f8f9fa;
                padding: 20px;
                border-top: 2px solid var(--pokemon-yellow);
            }

            .cart-total {
                text-align: center;
                font-size: 1.5rem;
                margin-bottom: 20px;
                color: var(--pokemon-dark);
            }

            .cart-actions {
                display: flex;
                gap: 15px;
                justify-content: center;
            }

            .btn-clear, .btn-checkout {
                padding: 12px 25px;
                border: none;
                border-radius: 25px;
                font-weight: bold;
                cursor: pointer;
                transition: all 0.3s ease;
            }

            .btn-clear {
                background: var(--pokemon-red);
                color: white;
            }

            .btn-clear:hover {
                background: #DC2626;
                transform: translateY(-2px);
            }

            .btn-checkout {
                background: linear-gradient(135deg, var(--pokemon-green), #059669);
                color: white;
            }

            .btn-checkout:hover {
                background: linear-gradient(135deg, #059669, var(--pokemon-green));
                transform: translateY(-2px);
                box-shadow: 0 10px 25px rgba(16, 185, 129, 0.4);
            }

            .empty-cart {
                text-align: center;
                padding: 40px;
                color: #666;
            }

            .empty-cart i {
                font-size: 4rem;
                color: var(--pokemon-blue);
                margin-bottom: 20px;
            }

            @media (max-width: 768px) {
                .cart-content {
                    width: 95%;
                    margin: 20px;
                }
                
                .cart-item {
                    flex-direction: column;
                    text-align: center;
                }
                
                .cart-item-quantity {
                    margin: 10px 0;
                }
            }
        `;

        document.head.appendChild(cartStyles);
        document.body.appendChild(cartButton);
        document.body.appendChild(cartModal);

        // Event listeners
        cartButton.addEventListener('click', () => this.toggleCart());
        cartModal.querySelector('.cart-close').addEventListener('click', () => this.closeCart());
        cartModal.querySelector('.cart-overlay').addEventListener('click', () => this.closeCart());
        cartModal.querySelector('.btn-clear').addEventListener('click', () => this.clearCart());
        cartModal.querySelector('.btn-checkout').addEventListener('click', () => this.checkout());
    }

    addItem(pokemon) {
        const existingItem = this.items.find(item => item.id === pokemon.id);
        
        if (existingItem) {
            existingItem.quantity += pokemon.quantity;
        } else {
            this.items.push({...pokemon});
        }
        
        this.updateCartDisplay();
        this.saveToStorage();
        this.showNotification(`¡${pokemon.name} agregado al carrito!`, 'success');
    }

    removeItem(id) {
        this.items = this.items.filter(item => item.id !== id);
        this.updateCartDisplay();
        this.saveToStorage();
    }

    updateQuantity(id, quantity) {
        const item = this.items.find(item => item.id === id);
        if (item) {
            if (quantity <= 0) {
                this.removeItem(id);
            } else {
                item.quantity = quantity;
                this.updateCartDisplay();
                this.saveToStorage();
            }
        }
    }

    clearCart() {
        this.items = [];
        this.updateCartDisplay();
        this.saveToStorage();
        this.showNotification('Carrito limpiado', 'info');
    }

    checkout() {
        if (this.items.length === 0) {
            this.showNotification('El carrito está vacío', 'warning');
            return;
        }

        this.showNotification(`¡Compra realizada! Total: $${this.total}`, 'success');
        this.createConfetti();
        this.clearCart();
        this.closeCart();
    }

    updateCartDisplay() {
        const cartCount = document.getElementById('cart-count');
        const cartItems = document.getElementById('cart-items');
        const cartTotal = document.getElementById('cart-total');
        
        // Actualizar contador
        const totalItems = this.items.reduce((sum, item) => sum + item.quantity, 0);
        cartCount.textContent = totalItems;
        
        // Actualizar total
        this.total = this.items.reduce((sum, item) => sum + (item.price * item.quantity), 0);
        cartTotal.textContent = this.total.toLocaleString();
        
        // Actualizar items
        if (this.items.length === 0) {
            cartItems.innerHTML = `
                <div class="empty-cart">
                    <i class="fa-solid fa-pokeball"></i>
                    <h4>Tu carrito está vacío</h4>
                    <p>¡Agrega algunos Pokémones para comenzar tu aventura!</p>
                </div>
            `;
        } else {
            cartItems.innerHTML = this.items.map(item => `
                <div class="cart-item">
                    <img src="/static/img/img_${item.id + 6}.jpg" alt="${item.name}" class="cart-item-image">
                    <div class="cart-item-info">
                        <div class="cart-item-name">${item.name}</div>
                        <div class="cart-item-price">$${item.price.toLocaleString()}</div>
                    </div>
                    <div class="cart-item-quantity">
                        <button class="quantity-btn" onclick="pokemonCart.updateQuantity(${item.id}, ${item.quantity - 1})">-</button>
                        <input type="number" class="quantity-input" value="${item.quantity}" min="1" max="10" 
                               onchange="pokemonCart.updateQuantity(${item.id}, parseInt(this.value))">
                        <button class="quantity-btn" onclick="pokemonCart.updateQuantity(${item.id}, ${item.quantity + 1})">+</button>
                    </div>
                    <button class="cart-item-remove" onclick="pokemonCart.removeItem(${item.id})">
                        <i class="fa-solid fa-trash"></i>
                    </button>
                </div>
            `).join('');
        }
    }

    toggleCart() {
        const modal = document.getElementById('cart-modal');
        modal.style.display = modal.style.display === 'block' ? 'none' : 'block';
    }

    closeCart() {
        document.getElementById('cart-modal').style.display = 'none';
    }

    showNotification(message, type = 'success') {
        const notification = document.createElement('div');
        notification.className = `pokemon-notification pokemon-notification-${type}`;
        notification.innerHTML = `
            <div class="pokemon-notification-content">
                <i class="fa-solid fa-pokeball"></i>
                <span>${message}</span>
            </div>
        `;
        
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: linear-gradient(135deg, var(--pokemon-blue), var(--pokemon-purple));
            color: white;
            padding: 15px 20px;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
            z-index: 10000;
            transform: translateX(100%);
            transition: transform 0.3s ease;
            font-family: 'Roboto', sans-serif;
            max-width: 300px;
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.style.transform = 'translateX(0)';
        }, 100);
        
        setTimeout(() => {
            notification.style.transform = 'translateX(100%)';
            setTimeout(() => {
                notification.remove();
            }, 300);
        }, 3000);
    }

    createConfetti() {
        const colors = ['#3B82F6', '#FCD34D', '#EF4444', '#10B981', '#8B5CF6'];
        const confettiCount = 100;
        
        for (let i = 0; i < confettiCount; i++) {
            const confetti = document.createElement('div');
            confetti.style.cssText = `
                position: fixed;
                width: 10px;
                height: 10px;
                background-color: ${colors[Math.floor(Math.random() * colors.length)]};
                left: ${Math.random() * window.innerWidth}px;
                top: -10px;
                border-radius: 50%;
                pointer-events: none;
                z-index: 9999;
                animation: confettiFall 3s linear forwards;
            `;
            
            document.body.appendChild(confetti);
            
            setTimeout(() => {
                confetti.remove();
            }, 3000);
        }
    }

    saveToStorage() {
        localStorage.setItem('pokemonCart', JSON.stringify(this.items));
    }

    loadFromStorage() {
        const saved = localStorage.getItem('pokemonCart');
        if (saved) {
            this.items = JSON.parse(saved);
        }
    }
}

// Inicializar el carrito cuando se carga la página
let pokemonCart;
document.addEventListener('DOMContentLoaded', function() {
    pokemonCart = new PokemonCart();
    
    // Agregar estilos para el confeti
    const style = document.createElement('style');
    style.textContent = `
        @keyframes confettiFall {
            0% {
                transform: translateY(0) rotate(0deg);
                opacity: 1;
            }
            100% {
                transform: translateY(100vh) rotate(360deg);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);
});
