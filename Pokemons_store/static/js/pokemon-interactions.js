// Interacciones Pokémon para la tienda online

document.addEventListener('DOMContentLoaded', function() {
    // Efectos de entrada para elementos
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('pokemon-fade-in');
            }
        });
    }, observerOptions);

    // Observar todos los elementos con clase pokemon-card
    document.querySelectorAll('.pokemon-card, .pokemon-feature-card, .pokemon-stat-card').forEach(el => {
        observer.observe(el);
    });

    // Efecto de hover para cards de Pokémon
    document.querySelectorAll('.product-card').forEach(card => {
        card.classList.add('pokemon-card-hover');
        
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-15px) scale(1.02)';
            this.style.boxShadow = '0 25px 50px rgba(0, 0, 0, 0.4)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
            this.style.boxShadow = '0 15px 35px rgba(0, 0, 0, 0.3)';
        });
    });

    // Efecto de click para botones Pokémon
    document.querySelectorAll('.pokemon-action-btn, .pokemon-cta-button').forEach(btn => {
        btn.classList.add('pokemon-button');
        
        btn.addEventListener('click', function(e) {
            // Crear efecto de ondas
            const ripple = document.createElement('span');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.width = ripple.style.height = size + 'px';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            ripple.classList.add('pokemon-ripple');
            
            this.appendChild(ripple);
            
            setTimeout(() => {
                ripple.remove();
            }, 600);
        });
    });

    // Efecto de brillo para títulos
    document.querySelectorAll('.hero-title, .inventory-title, .section-title').forEach(title => {
        title.classList.add('pokemon-glow-text');
    });

    // Efecto de partículas para el fondo
    document.querySelectorAll('.pokemon-hero, .pokemon-section').forEach(section => {
        section.classList.add('pokemon-particles');
    });

    // Animación de Pokéball en el navbar
    const pokeballIcon = document.querySelector('.navbar-brand i.fa-dragon');
    if (pokeballIcon) {
        pokeballIcon.addEventListener('mouseenter', function() {
            this.classList.add('pokeball-spin');
        });
        
        pokeballIcon.addEventListener('mouseleave', function() {
            this.classList.remove('pokeball-spin');
        });
    }

    // Efecto de shimmer para elementos importantes
    document.querySelectorAll('.pokemon-add-btn, .pokemon-cta-button').forEach(btn => {
        btn.classList.add('pokemon-shimmer');
    });

    // Efecto de pulso para elementos de llamada a la acción
    document.querySelectorAll('.pokemon-cta-button').forEach(btn => {
        btn.classList.add('pokemon-pulse');
    });

    // Efecto de hover para badges de tipo Pokémon
    document.querySelectorAll('.pokemon-badge').forEach(badge => {
        badge.classList.add('pokemon-type-badge');
    });

    // Efecto de loading para formularios
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                const originalText = submitBtn.innerHTML;
                submitBtn.innerHTML = '<span class="pokemon-loading"></span> Procesando...';
                submitBtn.disabled = true;
                
                // Restaurar después de 3 segundos (en caso de que no haya redirección)
                setTimeout(() => {
                    submitBtn.innerHTML = originalText;
                    submitBtn.disabled = false;
                }, 3000);
            }
        });
    });

    // Efecto de scroll suave para enlaces internos
    document.querySelectorAll('a[href^="#"]').forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Efecto de gradiente animado para el body
    document.body.classList.add('pokemon-gradient-bg');

    // Efecto de hover para enlaces del menú
    document.querySelectorAll('.nav-link, .menu-icon').forEach(link => {
        link.classList.add('pokemon-link');
    });

    // Efecto de modal Pokémon
    document.querySelectorAll('.pokemon-modal').forEach(modal => {
        modal.addEventListener('show.bs.modal', function() {
            const backdrop = document.querySelector('.modal-backdrop');
            if (backdrop) {
                backdrop.classList.add('pokemon-modal-backdrop');
            }
        });
    });

    // Efecto de entrada para la página
    document.body.style.opacity = '0';
    document.body.style.transform = 'translateY(20px)';
    
    setTimeout(() => {
        document.body.style.transition = 'all 0.6s ease-out';
        document.body.style.opacity = '1';
        document.body.style.transform = 'translateY(0)';
    }, 100);

    // Efecto de confeti al hacer clic en "Comprar Ahora"
    document.querySelectorAll('button[onclick*="buyNow"]').forEach(btn => {
        btn.addEventListener('click', function() {
            createConfetti();
        });
    });

    // Función para crear confeti
    function createConfetti() {
        const colors = ['#3B82F6', '#FCD34D', '#EF4444', '#10B981', '#8B5CF6'];
        const confettiCount = 50;
        
        for (let i = 0; i < confettiCount; i++) {
            const confetti = document.createElement('div');
            confetti.style.position = 'fixed';
            confetti.style.width = '10px';
            confetti.style.height = '10px';
            confetti.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
            confetti.style.left = Math.random() * window.innerWidth + 'px';
            confetti.style.top = '-10px';
            confetti.style.borderRadius = '50%';
            confetti.style.pointerEvents = 'none';
            confetti.style.zIndex = '9999';
            confetti.style.animation = 'confettiFall 3s linear forwards';
            
            document.body.appendChild(confetti);
            
            setTimeout(() => {
                confetti.remove();
            }, 3000);
        }
    }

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
        
        .pokemon-ripple {
            position: absolute;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.3);
            transform: scale(0);
            animation: ripple 0.6s linear;
            pointer-events: none;
        }
        
        @keyframes ripple {
            to {
                transform: scale(4);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);
});

// Función para mostrar notificaciones Pokémon
function showPokemonNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `pokemon-notification pokemon-notification-${type}`;
    notification.innerHTML = `
        <div class="pokemon-notification-content">
            <i class="fa-solid fa-pokeball"></i>
            <span>${message}</span>
        </div>
    `;
    
    // Estilos para la notificación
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
    `;
    
    document.body.appendChild(notification);
    
    // Animar entrada
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // Remover después de 3 segundos
    setTimeout(() => {
        notification.style.transform = 'translateX(100%)';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// Función mejorada para agregar al carrito
function addToCart(productId) {
    const quantity = document.getElementById(`quantity-${productId}`).value;
    showPokemonNotification(`¡Pokémon agregado al carrito! Cantidad: ${quantity}`, 'success');
    
    // Efecto visual en el botón
    const btn = event.target;
    btn.style.transform = 'scale(0.95)';
    setTimeout(() => {
        btn.style.transform = 'scale(1)';
    }, 150);
}

// Función mejorada para comprar ahora
function buyNow(productId) {
    const quantity = document.getElementById(`quantity-${productId}`).value;
    showPokemonNotification(`¡Compra realizada! Pokémon adquirido. Cantidad: ${quantity}`, 'success');
    
    // Efecto visual en el botón
    const btn = event.target;
    btn.style.transform = 'scale(0.95)';
    setTimeout(() => {
        btn.style.transform = 'scale(1)';
    }, 150);
}
