from flask import Flask, render_template, url_for, request, redirect, flash, session
from flask_login import LoginManager, login_user, logout_user, current_user, UserMixin
from flask_mail import Mail, Message
from config import config
from werkzeug.security import generate_password_hash, check_password_hash
import datetime
import os
import random
from datetime import datetime, timedelta

# Sistema de almacenamiento en memoria
users_db = {}
products_db = {}
user_counter = 1
product_counter = 1

class User(UserMixin):
    """Clase de usuario simple para Flask-Login"""
    def __init__(self, id, nombre, correo, password_hash, perfil='U', **kwargs):
        self.id = id
        self.nombre = nombre
        self.correo = correo
        self.password_hash = password_hash
        self.perfil = perfil
        self.estado = 'activo'
        # Datos adicionales
        for key, value in kwargs.items():
            setattr(self, key, value)
    
    def is_admin(self):
        return self.perfil == 'A'
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

def create_user(user_data):
    """Crear un nuevo usuario en memoria"""
    global user_counter
    user_id = user_counter
    user_counter += 1
    
    password_hash = generate_password_hash(user_data['clave'])
    
    user = User(
        id=user_id,
        nombre=user_data['nombre'],
        correo=user_data['correo'],
        password_hash=password_hash,
        perfil='U',
        telefono=user_data.get('telefono', ''),
        pais=user_data.get('pais', ''),
        pokemon_favorito=user_data.get('pokemon_favorito', ''),
        fecha_nacimiento=user_data.get('fecha_nacimiento', ''),
        genero=user_data.get('genero', ''),
        ciudad=user_data.get('ciudad', ''),
        biografia=user_data.get('biografia', '')
    )
    
    users_db[user_id] = user
    users_db[user.correo] = user  # Para búsqueda por email
    
    return user

def get_user_by_email(email):
    """Obtener usuario por email"""
    return users_db.get(email)

def email_exists(email):
    """Verificar si un email ya existe"""
    return email in users_db

def authenticate_user(email, password):
    """Autenticar usuario"""
    user = get_user_by_email(email)
    if user and user.check_password(password):
        return user
    return None

def create_sample_products():
    """Crear productos de muestra en memoria"""
    global product_counter
    
    sample_products = [
        {
            'id': product_counter,
            'nombre': 'Pikachu',
            'precio': 1500.00,
            'cantidad': 10,
            'categoria': 'Eléctrico',
            'descripcion': 'El Pokémon ratón más famoso del mundo. Su cola en forma de rayo es su característica más distintiva.',
            'nivel': 25,
            'ataque': 80,
            'defensa': 60,
            'velocidad': 90,
            'hp': 70,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/25.png'
        },
        {
            'id': product_counter + 1,
            'nombre': 'Charizard',
            'precio': 5000.00,
            'cantidad': 3,
            'categoria': 'Fuego/Volador',
            'descripcion': 'Un poderoso dragón de fuego que puede volar. Su aliento de fuego es devastador.',
            'nivel': 50,
            'ataque': 120,
            'defensa': 85,
            'velocidad': 100,
            'hp': 120,
            'rareza': 'epico',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/6.png'
        },
        {
            'id': product_counter + 2,
            'nombre': 'Blastoise',
            'precio': 4500.00,
            'cantidad': 5,
            'categoria': 'Agua',
            'descripcion': 'Una tortuga gigante con cañones de agua en su caparazón. Su defensa es impenetrable.',
            'nivel': 45,
            'ataque': 95,
            'defensa': 120,
            'velocidad': 70,
            'hp': 130,
            'rareza': 'epico',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/9.png'
        },
        {
            'id': product_counter + 3,
            'nombre': 'Mewtwo',
            'precio': 15000.00,
            'cantidad': 1,
            'categoria': 'Psíquico',
            'descripcion': 'El Pokémon legendario más poderoso. Creado genéticamente en un laboratorio.',
            'nivel': 80,
            'ataque': 150,
            'defensa': 90,
            'velocidad': 130,
            'hp': 150,
            'rareza': 'legendario',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/150.png'
        },
        {
            'id': product_counter + 4,
            'nombre': 'Squirtle',
            'precio': 800.00,
            'cantidad': 15,
            'categoria': 'Agua',
            'descripcion': 'Una pequeña tortuga que puede lanzar chorros de agua. Perfecto para entrenadores principiantes.',
            'nivel': 10,
            'ataque': 50,
            'defensa': 65,
            'velocidad': 40,
            'hp': 60,
            'rareza': 'comun',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/7.png'
        },
        {
            'id': product_counter + 5,
            'nombre': 'Charmander',
            'precio': 900.00,
            'cantidad': 12,
            'categoria': 'Fuego',
            'descripcion': 'Un pequeño dragón con una llama en su cola. Su evolución es impresionante.',
            'nivel': 12,
            'ataque': 60,
            'defensa': 50,
            'velocidad': 65,
            'hp': 55,
            'rareza': 'comun',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/4.png'
        },
        {
            'id': product_counter + 6,
            'nombre': 'Bulbasaur',
            'precio': 750.00,
            'cantidad': 18,
            'categoria': 'Planta/Veneno',
            'descripcion': 'Un Pokémon semilla que puede usar ataques de planta. Ideal para principiantes.',
            'nivel': 8,
            'ataque': 45,
            'defensa': 55,
            'velocidad': 45,
            'hp': 50,
            'rareza': 'comun',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/1.png'
        },
        {
            'id': product_counter + 7,
            'nombre': 'Eevee',
            'precio': 2000.00,
            'cantidad': 8,
            'categoria': 'Normal',
            'descripcion': 'Un Pokémon evolutivo único. Puede evolucionar en 8 formas diferentes.',
            'nivel': 20,
            'ataque': 70,
            'defensa': 70,
            'velocidad': 70,
            'hp': 70,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/133.png'
        },
        {
            'id': product_counter + 8,
            'nombre': 'Dragonite',
            'precio': 8000.00,
            'cantidad': 2,
            'categoria': 'Dragón/Volador',
            'descripcion': 'Un dragón gentil pero poderoso. Puede volar alrededor del mundo en 16 horas.',
            'nivel': 60,
            'ataque': 130,
            'defensa': 100,
            'velocidad': 80,
            'hp': 140,
            'rareza': 'epico',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/149.png'
        },
        {
            'id': product_counter + 9,
            'nombre': 'Snorlax',
            'precio': 3000.00,
            'cantidad': 4,
            'categoria': 'Normal',
            'descripcion': 'Un Pokémon gigante que duerme todo el día. Su defensa es impresionante.',
            'nivel': 35,
            'ataque': 100,
            'defensa': 120,
            'velocidad': 30,
            'hp': 200,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/143.png'
        },
        {
            'id': product_counter + 10,
            'nombre': 'Gyarados',
            'precio': 6000.00,
            'cantidad': 3,
            'categoria': 'Agua/Volador',
            'descripcion': 'Un Pokémon marino temible. Su ira es legendaria y devastadora.',
            'nivel': 45,
            'ataque': 140,
            'defensa': 90,
            'velocidad': 85,
            'hp': 120,
            'rareza': 'epico',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/130.png'
        },
        {
            'id': product_counter + 11,
            'nombre': 'Alakazam',
            'precio': 4000.00,
            'cantidad': 6,
            'categoria': 'Psíquico',
            'descripcion': 'Un Pokémon psíquico con un IQ de 5000. Sus poderes mentales son extraordinarios.',
            'nivel': 40,
            'ataque': 50,
            'defensa': 45,
            'velocidad': 120,
            'hp': 80,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/65.png'
        },
        {
            'id': product_counter + 12,
            'nombre': 'Machamp',
            'precio': 3500.00,
            'cantidad': 7,
            'categoria': 'Lucha',
            'descripcion': 'Un Pokémon luchador con 4 brazos. Puede lanzar 1000 puñetazos en 2 segundos.',
            'nivel': 38,
            'ataque': 130,
            'defensa': 80,
            'velocidad': 55,
            'hp': 100,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/68.png'
        },
        {
            'id': product_counter + 13,
            'nombre': 'Gengar',
            'precio': 4500.00,
            'cantidad': 5,
            'categoria': 'Fantasma/Veneno',
            'descripcion': 'Un Pokémon fantasma malicioso. Se esconde en las sombras para asustar.',
            'nivel': 42,
            'ataque': 80,
            'defensa': 70,
            'velocidad': 110,
            'hp': 90,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/94.png'
        },
        {
            'id': product_counter + 14,
            'nombre': 'Lapras',
            'precio': 2500.00,
            'cantidad': 9,
            'categoria': 'Agua/Hielo',
            'descripcion': 'Un Pokémon marino gentil que transporta personas en su espalda.',
            'nivel': 30,
            'ataque': 85,
            'defensa': 100,
            'velocidad': 60,
            'hp': 130,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/131.png'
        },
        {
            'id': product_counter + 15,
            'nombre': 'Mew',
            'precio': 20000.00,
            'cantidad': 1,
            'categoria': 'Psíquico',
            'descripcion': 'El Pokémon mítico más raro. Se dice que contiene el ADN de todos los Pokémon.',
            'nivel': 100,
            'ataque': 100,
            'defensa': 100,
            'velocidad': 100,
            'hp': 100,
            'rareza': 'legendario',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/151.png'
        },
        {
            'id': product_counter + 16,
            'nombre': 'Arcanine',
            'precio': 2800.00,
            'cantidad': 8,
            'categoria': 'Fuego',
            'descripcion': 'Un Pokémon leal y valiente. Su velocidad es legendaria.',
            'nivel': 32,
            'ataque': 110,
            'defensa': 80,
            'velocidad': 95,
            'hp': 110,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/59.png'
        },
        {
            'id': product_counter + 17,
            'nombre': 'Pidgeot',
            'precio': 1200.00,
            'cantidad': 15,
            'categoria': 'Normal/Volador',
            'descripcion': 'Un ave majestuosa que puede volar a velocidades supersónicas.',
            'nivel': 25,
            'ataque': 80,
            'defensa': 75,
            'velocidad': 101,
            'hp': 90,
            'rareza': 'comun',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/18.png'
        },
        {
            'id': product_counter + 18,
            'nombre': 'Rhydon',
            'precio': 2200.00,
            'cantidad': 10,
            'categoria': 'Tierra/Roca',
            'descripcion': 'Un Pokémon robusto con un cuerno en la cabeza. Su fuerza es impresionante.',
            'nivel': 28,
            'ataque': 130,
            'defensa': 120,
            'velocidad': 40,
            'hp': 120,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/112.png'
        },
        {
            'id': product_counter + 19,
            'nombre': 'Chansey',
            'precio': 1800.00,
            'cantidad': 12,
            'categoria': 'Normal',
            'descripcion': 'Un Pokémon curativo que puede sanar a otros. Su bondad es infinita.',
            'nivel': 22,
            'ataque': 5,
            'defensa': 5,
            'velocidad': 50,
            'hp': 250,
            'rareza': 'raro',
            'imagen': 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/113.png'
        }
    ]
    
    for product_data in sample_products:
        products_db[product_data['id']] = product_data
        product_counter += 1

def get_all_products():
    """Obtener todos los productos"""
    return list(products_db.values())

def get_products_by_category(categoria):
    """Obtener productos por categoría"""
    return [p for p in products_db.values() if categoria.lower() in p['categoria'].lower()]

def get_products_by_rarity(rareza):
    """Obtener productos por rareza"""
    return [p for p in products_db.values() if p['rareza'] == rareza]

def search_products(search_term):
    """Buscar productos por nombre"""
    return [p for p in products_db.values() if search_term.lower() in p['nombre'].lower()]

def get_product_by_id(product_id):
    """Obtener producto por ID"""
    return products_db.get(product_id)

def generate_profile_data(user):
    """Genera datos aleatorios del perfil del entrenador"""
    
    # Datos básicos del entrenador
    nivel_entrenador = random.randint(1, 100)
    pokemon_capturados = random.randint(0, 500)
    experiencia_total = random.randint(0, 1000)
    
    # Estadísticas de batalla
    batallas_ganadas = random.randint(0, 1000)
    batallas_perdidas = random.randint(0, 200)
    
    # Medallas y logros
    medallas_gimnasio = random.randint(0, 20)
    
    # Tipos de entrenador
    tipos_entrenador = [
        "Maestro Eléctrico", "Experto en Fuego", "Maestro del Agua", 
        "Especialista en Planta", "Maestro Psíquico", "Experto en Tierra",
        "Maestro Volador", "Especialista en Hielo", "Experto en Lucha",
        "Maestro Veneno", "Especialista en Roca", "Experto en Bicho",
        "Maestro Fantasma", "Especialista en Dragón", "Experto en Siniestro",
        "Maestro Acero", "Especialista en Hada", "Entrenador Versátil"
    ]
    tipo_entrenador = random.choice(tipos_entrenador)
    
    # Información personal
    edad = random.randint(15, 50)
    
    # Ciudades del universo Pokémon
    ciudades_pokemon = [
        "Pueblo Paleta", "Ciudad Verde", "Ciudad Azulona", "Ciudad Carmín",
        "Ciudad Celeste", "Ciudad Fucsia", "Ciudad Azafrán", "Ciudad Lavanda",
        "Ciudad Azulona", "Pueblo Paleta", "Ciudad Verde", "Ciudad Carmín",
        "Ciudad Celeste", "Ciudad Fucsia", "Ciudad Azafrán", "Ciudad Lavanda",
        "Ciudad Azulona", "Pueblo Paleta", "Ciudad Verde", "Ciudad Carmín"
    ]
    ciudad_origen = random.choice(ciudades_pokemon)
    
    # Fecha de inicio (coherente con la edad)
    fecha_actual = datetime.now()
    años_entrenando = random.randint(1, min(edad - 10, 20))  # Entre 1 y máximo 20 años
    fecha_inicio = fecha_actual - timedelta(days=años_entrenando * 365)
    
    # Créditos del entrenador
    creditos = random.randint(1000, 50000)
    
    # Pokémon favorito aleatorio
    pokemon_favoritos = [
        "Pikachu", "Charizard", "Blastoise", "Venusaur", "Mewtwo", "Mew",
        "Dragonite", "Snorlax", "Gyarados", "Alakazam", "Machamp", "Gengar",
        "Lapras", "Ditto", "Eevee", "Arcanine", "Pidgeot", "Rhydon",
        "Chansey", "Starmie", "Scyther", "Jolteon", "Flareon", "Vaporeon"
    ]
    pokemon_favorito = random.choice(pokemon_favoritos)
    
    # Equipo de 6 Pokémon aleatorios
    equipo_pokemon = []
    for _ in range(6):
        pokemon = random.choice(pokemon_favoritos)
        nivel = random.randint(5, 100)
        tipos = ["Normal", "Fuego", "Agua", "Planta", "Eléctrico", "Psíquico", 
                "Hielo", "Lucha", "Veneno", "Tierra", "Volador", "Roca", 
                "Bicho", "Fantasma", "Dragón", "Siniestro", "Acero", "Hada"]
        tipo = random.choice(tipos)
        equipo_pokemon.append({
            'nombre': pokemon,
            'nivel': nivel,
            'tipo': tipo
        })
    
    # Items del entrenador
    items_entrenador = [
        "Poción", "Superpoción", "Hiperpoción", "Revivir", "Max Revivir",
        "Poción Máxima", "Elixir", "Max Elixir", "Antídoto", "Despertar",
        "Cura Todo", "Piedra Evolutiva", "Piedra Fuego", "Piedra Agua",
        "Piedra Rayo", "Piedra Hoja", "Piedra Lunar", "Piedra Solar",
        "Piedra Día", "Piedra Noche", "Piedra Amanecer", "Piedra Atardecer"
    ]
    inventario = random.sample(items_entrenador, random.randint(5, 15))
    
    # Compras recientes
    compras_recientes = []
    for _ in range(random.randint(3, 8)):
        item = random.choice(items_entrenador)
        cantidad = random.randint(1, 5)
        precio = random.randint(50, 500)
        fecha_compra = fecha_actual - timedelta(days=random.randint(1, 30))
        compras_recientes.append({
            'item': item,
            'cantidad': cantidad,
            'precio': precio,
            'fecha': fecha_compra.strftime('%d/%m/%Y')
        })
    
    # Avatar del entrenador
    avatares_entrenador = [
        "ash", "misty", "brock", "gary", "may", "drew", "dawn", "paul",
        "iris", "cilan", "serena", "clemont", "bonnie", "lillie", "gladion",
        "mallow", "lana", "kiawe", "sophocles", "goh", "chloe"
    ]
    avatar = random.choice(avatares_entrenador)
    
    return {
        'nivel_entrenador': nivel_entrenador,
        'pokemon_capturados': pokemon_capturados,
        'experiencia_total': experiencia_total,
        'batallas_ganadas': batallas_ganadas,
        'batallas_perdidas': batallas_perdidas,
        'medallas_gimnasio': medallas_gimnasio,
        'tipo_entrenador': tipo_entrenador,
        'edad': edad,
        'ciudad_origen': ciudad_origen,
        'fecha_inicio': fecha_inicio.strftime('%d/%m/%Y'),
        'creditos': creditos,
        'pokemon_favorito': pokemon_favorito,
        'equipo_pokemon': equipo_pokemon,
        'inventario': inventario,
        'compras_recientes': compras_recientes,
        'avatar': avatar,
        'porcentaje_victorias': round((batallas_ganadas / (batallas_ganadas + batallas_perdidas)) * 100, 1) if (batallas_ganadas + batallas_perdidas) > 0 else 0
    }

pokemonApp = Flask(__name__)

environment = os.environ.get('FLASK_ENV', 'development')
pokemonApp.config.from_object(config[environment])
pokemonApp.config.from_object(config['mail'])

# Configurar Flask-Mail
mail = Mail(pokemonApp)

# Login Manager
login_manager = LoginManager(pokemonApp)
login_manager.login_view = 'signin'
login_manager.login_message = 'Por favor inicia sesión para acceder a esta página'
login_manager.login_message_category = 'info'

@login_manager.user_loader
def load_user(user_id):
    """Cargar usuario para Flask-Login"""
    return users_db.get(int(user_id))

# Inicializar datos de muestra
create_sample_products()

@pokemonApp.context_processor
def navigation_context():
    """Contexto para la navegación"""
    if current_user.is_authenticated:
        inu = f'<a class="nav-link active" aria-current="page">{current_user.nombre}</a>'
        re = '<a class="nav-link" href="/signout">Cerrar Sesión</a>'
    else:
        inu = '<a class="nav-link active" aria-current="page" href="/signin">Iniciar Sesión</a>'
        re = '<a class="nav-link" href="/signup">Registrar</a>'

    return dict(iniciar=inu, registrar=re)

@pokemonApp.route('/')
def home():
    """Página principal"""
    return render_template('home.html')

@pokemonApp.route('/user')
def user_dashboard():
    """Dashboard del usuario"""
    if not current_user.is_authenticated:
        flash('Debes iniciar sesión para acceder a esta página', 'warning')
        return redirect(url_for('signin'))
    
    # Generar datos aleatorios del perfil
    stats = generate_profile_data(current_user)
    return render_template('user.html', stats=stats)

@pokemonApp.route('/dashboard')
def dashboard():
    """Dashboard principal (redirige a la tienda)"""
    return redirect(url_for('list_products'))

@pokemonApp.route('/signup', methods=['GET', 'POST'])
def signup():
    """Registro de nuevos usuarios"""
    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            user_data = {
                'nombre': request.form['nombre'],
                'correo': request.form['correo'],
                'clave': request.form['clave'],
                'telefono': request.form.get('telefono'),
                'pais': request.form.get('pais'),
                'pokemon_favorito': request.form.get('pokemon_favorito'),
                'fecha_nacimiento': request.form.get('fecha_nacimiento'),
                'genero': request.form.get('genero'),
                'ciudad': request.form.get('ciudad'),
                'biografia': request.form.get('biografia')
            }
            
            # Validar datos requeridos
            if not user_data['nombre'] or not user_data['correo'] or not user_data['clave']:
                flash('Todos los campos obligatorios deben ser completados', 'error')
                return render_template('signup.html')
            
            # Verificar si el email ya existe
            if email_exists(user_data['correo']):
                flash('Este correo electrónico ya está registrado', 'error')
                return render_template('signup.html')
            
            # Crear usuario
            new_user = create_user(user_data)
            
            if new_user:
                # Iniciar sesión automáticamente después de registrarse
                login_user(new_user)
                session['NombreU'] = new_user.nombre
                session['PerfilU'] = new_user.perfil
                session['UserID'] = new_user.id
                # Enviar email de bienvenida
                try:
                    msg = Message(
                        subject='¡Bienvenido a Pokémon Store!', 
                        recipients=[new_user.correo]
                    )
                    msg.html = render_template('mail.html', nombre=new_user.nombre)
                    
                    # Intentar adjuntar imagen si existe
                    try:
                        with pokemonApp.open_resource(os.path.join('static', 'img', 'guta.jpg')) as img:
                            msg.attach('guta.jpg', 'image/jpg', img.read(), headers={'Content-ID': '<Img>'})
                    except FileNotFoundError:
                        pass  # Imagen no encontrada, continuar sin ella
                    
                    mail.send(msg)
                    flash('¡Registro exitoso! Revisa tu correo para el mensaje de bienvenida.', 'success')
                except Exception as e:
                    print(f"Error sending email: {e}")
                    flash('¡Registro exitoso! (Error al enviar email de bienvenida)', 'warning')
                
                # Llevar al perfil para ver sus datos
                return redirect(url_for('user_profile'))
            else:
                flash('Error al crear la cuenta. Inténtalo de nuevo.', 'error')
                return render_template('signup.html')
                
        except Exception as e:
            print(f"Error in signup: {e}")
            flash('Error interno del servidor. Inténtalo de nuevo.', 'error')
            return render_template('signup.html')
    else:
        return render_template('signup.html')
    
@pokemonApp.route('/signin', methods=['GET', 'POST'])
def signin():
    """Inicio de sesión"""
    if request.method == 'POST':
        try:
            correo = request.form['correo']
            clave = request.form['clave']
            
            # Autenticar usuario
            user = authenticate_user(correo, clave)
            
            if user:
                if user.estado == 'activo':
                    login_user(user)
                    session['NombreU'] = user.nombre
                    session['PerfilU'] = user.perfil
                    session['UserID'] = user.id
                    
                    flash(f'¡Bienvenido de vuelta, {user.nombre}!', 'success')
                    
                    # Ir al perfil para ver sus datos
                    return redirect(url_for('user_profile'))
                else:
                    flash('Tu cuenta está inactiva. Contacta al administrador.', 'error')
            else:
                flash('Correo o contraseña incorrectos', 'error')
                
        except Exception as e:
            print(f"Error in signin: {e}")
            flash('Error interno del servidor. Inténtalo de nuevo.', 'error')
    
    return render_template('signin.html')

@pokemonApp.route('/signout', methods=['GET', 'POST'])
def signout():
    """Cerrar sesión"""
    if current_user.is_authenticated:
        flash(f'¡Hasta luego, {current_user.nombre}!', 'info')
    logout_user()
    session.clear()
    return redirect(url_for('home'))

@pokemonApp.route('/admin')
def admin_dashboard():
    """Dashboard de administrador"""
    if not current_user.is_authenticated or not current_user.is_admin():
        flash('Acceso denegado. Se requieren permisos de administrador.', 'error')
        return redirect(url_for('home'))
    
    return render_template('admin.html')

@pokemonApp.route('/usuarios', methods=['GET', 'POST'])
def list_users():
    """Lista de usuarios (solo administradores)"""
    if not current_user.is_authenticated or not current_user.is_admin():
        flash('Acceso denegado. Se requieren permisos de administrador.', 'error')
        return redirect(url_for('home'))
    
    try:
        # Obtener parámetros de paginación
        page = int(request.args.get('page', 1))
        per_page = 10
        offset = (page - 1) * per_page
        
        # Obtener usuarios (solo los que son objetos User, no emails)
        usuarios = [user for user in users_db.values() if isinstance(user, User)]
        
        return render_template('usuarios.html', usuarios=usuarios, page=page)
        
    except Exception as e:
        print(f"Error getting users: {e}")
        flash('Error al cargar la lista de usuarios', 'error')
        return redirect(url_for('admin_dashboard'))

@pokemonApp.route('/perfil', methods=['GET', 'POST'])
@pokemonApp.route('/profile', methods=['GET', 'POST'])
def user_profile():
    """Perfil del usuario"""
    if not current_user.is_authenticated:
        flash('Debes iniciar sesión para acceder a esta página', 'warning')
        return redirect(url_for('signin'))
    
    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            update_data = {}
            
            if request.form.get('nombre'):
                update_data['nombre'] = request.form['nombre']
            if request.form.get('telefono'):
                update_data['telefono'] = request.form['telefono']
            if request.form.get('pais'):
                update_data['pais'] = request.form['pais']
            if request.form.get('ciudad'):
                update_data['ciudad'] = request.form['ciudad']
            if request.form.get('pokemon_favorito'):
                update_data['pokemon_favorito'] = request.form['pokemon_favorito']
            if request.form.get('biografia'):
                update_data['biografia'] = request.form['biografia']
            if request.form.get('fecha_nacimiento'):
                update_data['fecha_nacimiento'] = request.form['fecha_nacimiento']
            if request.form.get('genero'):
                update_data['genero'] = request.form['genero']
            
            # Actualizar contraseña si se proporciona
            if request.form.get('nueva_clave'):
                if request.form['nueva_clave'] == request.form['confirmar_clave']:
                    update_data['clave'] = request.form['nueva_clave']
                else:
                    flash('Las contraseñas no coinciden', 'error')
                    return render_template('perfil.html')
            
            # Actualizar usuario
            if update_data:
                # Aplicar cambios al usuario en memoria
                for key, value in update_data.items():
                    if key == 'clave':
                        current_user.password_hash = generate_password_hash(value)
                    else:
                        setattr(current_user, key, value)
                # Persistir en el store en memoria
                users_db[current_user.id] = current_user
                users_db[current_user.correo] = current_user
                flash('Perfil actualizado exitosamente', 'success')
            else:
                flash('No hay cambios para guardar', 'info')
                
        except Exception as e:
            print(f"Error updating profile: {e}")
            flash('Error al actualizar el perfil', 'error')
    
    # Generar datos aleatorios del perfil
    profile_data = generate_profile_data(current_user)
    return render_template('perfil.html', stats=profile_data)

@pokemonApp.route('/productos')
def list_products():
    """Lista de productos (Pokémones)"""
    try:
        # Obtener parámetros de filtrado
        categoria = request.args.get('categoria', '')
        rareza = request.args.get('rareza', '')
        search = request.args.get('search', '')
        page = int(request.args.get('page', 1))
        per_page = 12
        offset = (page - 1) * per_page
        
        # Obtener productos según filtros
        if search:
            productos = search_products(search)
        elif categoria:
            productos = get_products_by_category(categoria)
        elif rareza:
            productos = get_products_by_rarity(rareza)
        else:
            productos = get_all_products()
        
        # Obtener categorías para el filtro
        categorias = list(set([p['categoria'] for p in products_db.values()]))
        
        # Obtener estadísticas
        stats = {
            'total_productos': len(products_db),
            'total_categorias': len(categorias),
            'precio_promedio': sum(p['precio'] for p in products_db.values()) / len(products_db) if products_db else 0,
            'stock_total': sum(p['cantidad'] for p in products_db.values()) if products_db else 0,
            'productos_disponibles': len([p for p in products_db.values() if p['cantidad'] > 0]) if products_db else 0
        }
        
        return render_template('productos.html', 
                             productos=productos, 
                             categorias=categorias, 
                             stats=stats,
                             current_categoria=categoria,
                             current_rareza=rareza,
                             current_search=search,
                             page=page)
        
    except Exception as e:
        print(f"Error getting products: {e}")
        flash('Error al cargar los productos', 'error')
        return redirect(url_for('home'))

@pokemonApp.route('/producto/<int:product_id>')
def product_detail(product_id):
    """Detalle de un producto específico"""
    try:
        producto = get_product_by_id(product_id)
        if not producto:
            flash('Producto no encontrado', 'error')
            return redirect(url_for('list_products'))
        
        return render_template('pokemon-detail.html', producto=producto)
        
    except Exception as e:
        print(f"Error getting product detail: {e}")
        flash('Error al cargar el producto', 'error')
        return redirect(url_for('list_products'))

@pokemonApp.route('/achievements')
def achievements():
    """Página de logros"""
    if not current_user.is_authenticated:
        flash('Debes iniciar sesión para acceder a esta página', 'warning')
        return redirect(url_for('signin'))
    return render_template('achievements.html')

@pokemonApp.route('/evolution')
def evolution():
    """Página de evolución"""
    if not current_user.is_authenticated:
        flash('Debes iniciar sesión para acceder a esta página', 'warning')
        return redirect(url_for('signin'))
    return render_template('evolution.html')

@pokemonApp.route('/sUsuario')
def sUsuario():
    """Alias para /usuarios"""
    return redirect(url_for('list_users'))

@pokemonApp.route('/sProducto')
def sProducto():
    """Alias para /productos"""
    return redirect(url_for('list_products'))

# Manejo de errores
@pokemonApp.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@pokemonApp.errorhandler(500)
def internal_error(error):
    db.connection.rollback()
    return render_template('500.html'), 500

if __name__ == '__main__':
    pokemonApp.run(port=3300, debug=True)