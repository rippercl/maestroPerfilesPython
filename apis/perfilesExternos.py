from flask import Blueprint, request, jsonify
from db.connection import db_connection  # Importamos la conexión de db.py

perfilesExternos_bp = Blueprint('perfilesExternos', __name__)

#####################################################################################################
# listar perfiles externos
@perfilesExternos_bp.route('/listarPerfilesExternos', methods=['GET'])
def listar_perfiles_externos():
    codigo_tipo_perfil_externo = request.args.get('codigoTipoPerfilExterno', default=None, type=str)
    
    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMListaPerfilesExternosV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoTipoPerfilExterno = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, codigo_tipo_perfil_externo)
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
            perfiles_externos = []
            for row in rows:
                perfiles_externos.append({
                    'codigoAplicacion': row.codigoAplicacion,
                    'codigoPerfilExterno': row.codigoPerfilExterno,
                    'nombre': row.nombre,
                    'descripcion': row.descripcion,
                    'estado': row.estado,
                    'fechaCreacion': row.fechaCreacion.isoformat() if row.fechaCreacion else None,
                    'fechaModificacion': row.fechaModificacion.isoformat() if row.fechaModificacion else None,
                    'codigoUsuarioCreacion': row.codigoUsuarioCreacion,
                    'codigoUsuarioModificacion': row.codigoUsuarioModificacion
                })

            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno,
                'perfilesExternos': perfiles_externos
            })
        else:
            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno if iPRMCodigoRetorno == 0 else 'No se encontraron perfiles externos.',
                'perfilesExternos': []
            })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al listar perfiles externos: {str(e)}'
        })

@perfilesExternos_bp.route('/crearPerfilExterno', methods=['POST'])
def crear_perfil_externo():
    datos = request.get_json()
    vcPRMCodigoAplicacion = datos.get('codigoAplicacion')
    vcPRMCodigoPerfilExterno = datos.get('codigoPerfilExterno')
    vcPRMNombre = datos.get('nombre')
    vcPRMDescripcion = datos.get('descripcion')
    cPRMEstado = datos.get('estado')
    vcPRMCodigoUsuarioCreacion = datos.get('codigoUsuarioCreacion')
    vcPRMCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')
    
    if not vcPRMCodigoAplicacion or not vcPRMCodigoPerfilExterno or not vcPRMNombre:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': 'El código de aplicación, código de perfil externo y nombre son requeridos.'
        })

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMCreaPerfilExternoV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoAplicacion = ?,
                @vcPRMCodigoPerfilExterno = ?,
                @vcPRMNombre = ?,
                @vcPRMDescripcion = ?,
                @cPRMEstado = ?,
                @vcPRMCodigoUsuarioCreacion = ?,
                @vcPRMCodigoUsuarioModificacion = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, 
                      vcPRMCodigoAplicacion, 
                      vcPRMCodigoPerfilExterno,
                      vcPRMNombre, 
                      vcPRMDescripcion,
                      cPRMEstado,
                      vcPRMCodigoUsuarioCreacion,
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
            'glosaRetorno': f'Error al crear el perfil externo: {str(e)}'
        })

###################################################################
# actualizar perfil externo
@perfilesExternos_bp.route('/actualizarPerfilExterno', methods=['PUT'])
def actualizar_perfil_externo():
    datos = request.get_json()
    vcPRMCodigoAplicacion = datos.get('codigoAplicacion')
    vcPRMCodigoPerfilExterno = datos.get('codigoPerfilExterno')
    vcPRMNombre = datos.get('nombre')
    vcPRMDescripcion = datos.get('descripcion')
    cPRMEstado = datos.get('estado')
    vcPRMCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')
    
    if not vcPRMCodigoAplicacion or not vcPRMCodigoPerfilExterno or not vcPRMNombre:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': 'El código de aplicación, código de perfil externo y nombre son requeridos.'
        })

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMActualizaPerfilExternoV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoAplicacion = ?,
                @vcPRMCodigoPerfilExterno = ?,
                @vcPRMNombre = ?,
                @vcPRMDescripcion = ?,
                @cPRMEstado = ?,
                @vcPRMCodigoUsuarioModificacion = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, 
                      vcPRMCodigoAplicacion, 
                      vcPRMCodigoPerfilExterno,
                      vcPRMNombre, 
                      vcPRMDescripcion,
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
            'glosaRetorno': f'Error al actualizar el perfil externo: {str(e)}'
        })

###################################################################
# cambiar estado perfil externo
@perfilesExternos_bp.route('/cambiarEstadoPerfilExterno', methods=['POST'])
def cambiarEstado_perfil_externo():
    datos = request.get_json()
    vcPRMCodigoAplicacion = datos.get('codigoAplicacion')
    vcPRMCodigoPerfilExterno = datos.get('codigoPerfilExterno')
    cPRMEstado = datos.get('estado')
    vcPRMCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            EXEC [dbo].[spADMCambiaEstadoPerfilExternoV3] 
                @iPRMCodigoRetorno = ?, 
                @vcPRMGlosaRetorno = ?, 
                @vcPRMCodigoAplicacion = ?, 
                @vcPRMCodigoPerfilExterno = ?, 
                @cPRMEstado = ?, 
                @vcPRMCodigoUsuarioModificacion = ?
        """

        iPRMCodigoRetorno = 0
        vcPRMGlosaRetorno = ''

        cursor.execute(sql,
                       iPRMCodigoRetorno,
                       vcPRMGlosaRetorno,
                       vcPRMCodigoAplicacion,
                       vcPRMCodigoPerfilExterno,
                       cPRMEstado,
                       vcPRMCodigoUsuarioModificacion)

        # Recuperar los valores de salida del procedimiento almacenado
        #cursor.execute("SELECT ?, ?", cursor.output_parameters(1, 2))
        #iPRMCodigoRetorno, vcPRMGlosaRetorno = cursor.fetchone()
        
        # Captura el conjunto de resultados con los valores de salida
        cursor.nextset()  # Mueve al siguiente conjunto de resultados
        resultado = cursor.fetchone()
        iPRMCodigoRetorno = resultado.CodigoRetorno
        vcPRMGlosaRetorno = resultado.GlosaRetorno
        
        
        conn.commit()
        cursor.close()

        return jsonify({
            'codigoRetorno': iPRMCodigoRetorno,
            'glosaRetorno': vcPRMGlosaRetorno
        })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al ejecutar el procedimiento almacenado: {str(e)}'
        })

###################################################################
# eliminar perfil externo
@perfilesExternos_bp.route('/eliminarPerfilExterno', methods=['DELETE'])
def eliminar_perfil_externo():
    datos = request.get_json()
    vcPRMCodigoAplicacion = datos.get('codigoAplicacion')
    vcPRMCodigoPerfilExterno = datos.get('codigoPerfilExterno')
    
    if not vcPRMCodigoAplicacion or not vcPRMCodigoPerfilExterno:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': 'El código de aplicación y el código de perfil externo son requeridos.'
        })

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMEliminaPerfilExternoV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoAplicacion = ?,
                @vcPRMCodigoPerfilExterno = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, 
                      vcPRMCodigoAplicacion, 
                      vcPRMCodigoPerfilExterno)
        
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
            'glosaRetorno': f'Error al eliminar el perfil externo: {str(e)}'
        })



if __name__ == '__main__':
    perfilesExternos_bp.run(debug=True)