from django.db import migrations

# Render (plan gratuito) borra la base SQLite en cada redeploy o reinicio, así que
# estos datos se recargan solos en cada build y el frontend nunca queda vacío.
CATEGORIAS = [
    ('Entradas', 'Para abrir el apetito', True),
    ('Fondos', 'Platos principales de la casa', True),
    ('Postres', 'Dulces caseros para cerrar', True),
    ('Bebidas', 'Jugos naturales y bebidas', False),
]

PLATOS = [
    ('Empanada de pino', 2500, 'Entradas', True),
    ('Sopaipillas con pebre', 1800, 'Entradas', True),
    ('Pastel de choclo', 8500, 'Fondos', True),
    ('Lomo saltado', 8990, 'Fondos', True),
    ('Cazuela de vacuno', 7500, 'Fondos', False),
    ('Leche asada', 3500, 'Postres', True),
    ('Mote con huesillo', 2800, 'Postres', True),
]


def cargar_datos(apps, schema_editor):
    Categoria = apps.get_model('catalogo', 'Categoria')
    Plato = apps.get_model('catalogo', 'Plato')

    for nombre, descripcion, activa in CATEGORIAS:
        Categoria.objects.get_or_create(
            nombre=nombre,
            defaults={'descripcion': descripcion, 'activa': activa},
        )

    for nombre, precio, categoria, disponible in PLATOS:
        Plato.objects.get_or_create(
            nombre=nombre,
            defaults={'precio': precio, 'categoria': categoria, 'disponible': disponible},
        )


class Migration(migrations.Migration):

    dependencies = [
        ('catalogo', '0003_chefs_de_ejemplo'),
    ]

    operations = [
        # Al revertir no se borra nada, para no eliminar registros creados a mano.
        migrations.RunPython(cargar_datos, migrations.RunPython.noop),
    ]
