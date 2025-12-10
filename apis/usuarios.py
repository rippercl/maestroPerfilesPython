from flask import Blueprint, request, jsonify
from db.connection import db_connection  # Importamos la conexión de db.py

usuarios_bp = Blueprint('usuarios', __name__)

################################################################################
# listar usuarios
@usuarios_bp.route('/usuarios', methods=['GET'])
def get_usuarios():
    codigo_usuario = request.args.get('codigo_usuario', default=None, type=str)

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMListaUsuariosV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoUsuario = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, codigo_usuario)
        rows = cursor.fetchall()
        
        # Obtener los valores de retorno
        result = cursor.nextset()  # Avanzar al siguiente conjunto de resultados
        if result:
            return_values = cursor.fetchone()
            iPRMCodigoRetorno = return_values[0]
            vcPRMGlosaRetorno = return_values[1]
        else:
            iPRMCodigoRetorno = -1
            vcPRMGlosaRetorno = "Error al obtener los valores de retorno"
        
        cursor.close()

        if rows:
            usuarios = []
            for row in rows:
                usuarios.append({
                    'codigoUsuario': row.codigoUsuario,
                    'nombre': row.nombre,
                    'correoElectronico': row.correoElectronico,
                    'estado': row.estado,
                    'fechaCreacion': row.fechaCreacion.isoformat() if row.fechaCreacion else None,
                    'fechaModificacion': row.fechaModificacion.isoformat() if row.fechaModificacion else None,
                    'codigoUsuarioCreacion': row.codigoUsuarioCreacion,
                    'codigoUsuarioModificacion': row.codigoUsuarioModificacion
                })

            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno,
                'usuarios': usuarios
            })

        else:
            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno if iPRMCodigoRetorno != 0 else 'No se encontraron usuarios.',
                'usuarios': []
            })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al consultar la base de datos: {str(e)}'
        })

################################################################################
# crear usuario
@usuarios_bp.route('/crearUsuario', methods=['POST'])
def crear_usuario():
    datos = request.get_json()
    vcCodigoUsuario = datos.get('codigoUsuario')
    vcNombre = datos.get('nombre')
    vcCorreoElectronico = datos.get('correoElectronico')
    cEstado = datos.get('estado')
    dFechaCreacion = datos.get('fechaCreacion')
    dFechaModificacion = datos.get('fechaModificacion')
    vcCodigoUsuarioCreacion = datos.get('codigoUsuarioCreacion')
    vcCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iCodigoRetorno int,
                    @vcGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMCreaUsuarioV2] 
                @iCodigoRetorno = @iCodigoRetorno OUTPUT, 
                @vcGlosaRetorno = @vcGlosaRetorno OUTPUT, 
                @vcCodigoUsuario = ?,
                @vcNombre = ?,
                @vcCorreoElectronico = ?,
                @cEstado = ?,
                @dFechaCreacion = ?,
                @dFechaModificacion = ?,
                @vcCodigoUsuarioCreacion = ?,
                @vcCodigoUsuarioModificacion = ?
                
            SELECT  @iCodigoRetorno as 'iCodigoRetorno',
                    @vcGlosaRetorno as 'vcGlosaRetorno'
        """
        
        cursor.execute(sql, 
                      vcCodigoUsuario, 
                      vcNombre, 
                      vcCorreoElectronico, 
                      cEstado, 
                      dFechaCreacion, 
                      dFechaModificacion, 
                      vcCodigoUsuarioCreacion, 
                      vcCodigoUsuarioModificacion)
        
        # Obtener los valores de retorno
        return_values = cursor.fetchone()
        if return_values:
            iCodigoRetorno = return_values[0]
            vcGlosaRetorno = return_values[1]
        else:
            iCodigoRetorno = -1
            vcGlosaRetorno = "Error al obtener los valores de retorno"
        
        cursor.commit()
        cursor.close()

        return jsonify({
            'codigoRetorno': iCodigoRetorno,
            'glosaRetorno': vcGlosaRetorno
        })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al crear el usuario: {str(e)}'
        })

################################################################################
# actualizar usuario
@usuarios_bp.route('/actualizarUsuario', methods=['POST'])
def actualizar_usuario():
    datos = request.get_json()
    vcPRMCodigoUsuario = datos.get('codigoUsuario')
    vcPRMNombre = datos.get('nombre')
    vcPRMCorreoElectronico = datos.get('correoElectronico')
    cPRMEstado = datos.get('estado')
    vcPRMCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMActualizaUsuarioV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoUsuario = ?,
                @vcPRMNombre = ?,
                @vcPRMCorreoElectronico = ?,
                @cPRMEstado = ?,
                @vcPRMCodigoUsuarioModificacion = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, 
                      vcPRMCodigoUsuario, 
                      vcPRMNombre, 
                      vcPRMCorreoElectronico, 
                      cPRMEstado, 
                      vcPRMCodigoUsuarioModificacion)
        
        # Obtener los valores de retorno
        return_values = cursor.fetchone()
        if return_values:
            iPRMCodigoRetorno = return_values[0]
            vcPRMGlosaRetorno = return_values[1]
        else:
            iPRMCodigoRetorno = -1
            vcPRMGlosaRetorno = "Error al obtener los valores de retorno"
        
        cursor.commit()
        cursor.close()

        return jsonify({
            'codigoRetorno': iPRMCodigoRetorno,
            'glosaRetorno': vcPRMGlosaRetorno
        })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al actualizar el usuario: {str(e)}'
        })

################################################################################
# eliminar usuario
@usuarios_bp.route('/eliminarUsuario', methods=['POST'])
def eliminar_usuario():
    datos = request.get_json()
    vcPRMCodigoUsuario = datos.get('codigoUsuario')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMEliminaUsuarioV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoUsuario = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, vcPRMCodigoUsuario)
        
        # Obtener los valores de retorno
        return_values = cursor.fetchone()
        if return_values:
            iPRMCodigoRetorno = return_values[0]
            vcPRMGlosaRetorno = return_values[1]
        else:
            iPRMCodigoRetorno = -1
            vcPRMGlosaRetorno = "Error al obtener los valores de retorno"
        
        cursor.commit()
        cursor.close()

        return jsonify({
            'codigoRetorno': iPRMCodigoRetorno,
            'glosaRetorno': vcPRMGlosaRetorno
        })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al eliminar el usuario: {str(e)}'
        })

if __name__ == '__main__':
    usuarios_bp.run(debug=True)