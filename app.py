from flask import Flask
from apis.usuarios import usuarios_bp
from apis.servicios import servicios_bp
#from apis.aplicacionesA import aplicaciones_bp
from apis.aplicaciones import aplicaciones_bp
from apis.perfiles import perfiles_bp
from apis.roles import roles_bp
from apis.usuariosExternos import usuariosExternos_bp
from apis.perfilesExternos import perfilesExternos_bp


app = Flask(__name__)

# Registrar los Blueprints
app.register_blueprint(usuarios_bp)
app.register_blueprint(servicios_bp)
app.register_blueprint(aplicaciones_bp)
app.register_blueprint(perfiles_bp)
app.register_blueprint(roles_bp)
app.register_blueprint(usuariosExternos_bp)
app.register_blueprint(perfilesExternos_bp)


if __name__ == '__main__':
    app.run(debug=True)
