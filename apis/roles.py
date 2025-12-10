from flask import Blueprint, request, jsonify
from db.connection import db_connection  # Importamos la conexión de db.py

roles_bp = Blueprint('roles', __name__)

@roles_bp.route('/roles', methods=['GET'])
def get_servicios():
    tipo_rol = request.args.get('tipo_rol', default=None, type=str)

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            EXEC [dbo].[spADMListaRolesV2] 
                @iPRMCodigoRetorno = ?, 
                @vcPRMGlosaRetorno = ?, 
                @vcPRMCodigoTipoRol = ?
        """

        iPRMCodigoRetorno = 0
        vcPRMGlosaRetorno = ''
        
        cursor.execute(sql, iPRMCodigoRetorno, vcPRMGlosaRetorno, tipo_rol)
        rows = cursor.fetchall()

        cursor.close()

        if rows:
            roles = []
            for row in rows:
                roles.append({
                    #'codigoAplicacion' : row.codigoAplicacion,
                    'codigoRol': row.codigoRol,
                    'nombre': row.nombre,
                    'descripcion': row.descripcion,
                    'estado': row.estado,
                    'fechaCreacion': row.fechaCreacion.isoformat(),
                    'fechaModificacion': row.fechaModificacion.isoformat(),
                    'codigoUsuarioCreacion': row.codigoUsuarioCreacion,
                    'codigoUsuarioModificacion': row.codigoUsuarioModificacion
                })

            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno,
                'servicios': roles
            })

        else:
            return jsonify({
                'codigoRetorno': -1,
                'glosaRetorno': 'No se encontraron roles.'
            })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al consultar la base de datos: {str(e)}'
        })

if __name__ == '__main__':
    roles_bp.run(debug=True)