from flask import Blueprint, request, jsonify
from db.connection import db_connection  # Importamos la conexión de db.py

usuariosExternos_bp = Blueprint('usuariosExternos', __name__)

##########################################################################################
# listar usuario externos
@usuariosExternos_bp.route('/listarUsuariosExternos', methods=['GET'])
def listar_usuarios_externos():
    run_usuario_externo = request.args.get('run_usuario_externo', default=None, type=str)

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMListaUsuariosExternosV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMRunUsuarioExterno = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, run_usuario_externo)
        rows = cursor.fetchall()
        
        # Avanzar al siguiente conjunto de resultados para obtener los valores de retorno
        result = cursor.nextset()
        if result:
            return_values = cursor.fetchone()
            iPRMCodigoRetorno = return_values[0]
            vcPRMGlosaRetorno = return_values[1]
        else:
            iPRMCodigoRetorno = -1
            vcPRMGlosaRetorno = "Error al obtener los valores de retorno"
        
        cursor.close()

        if rows:
            usuarios_externos = []
            for row in rows:
                # In the listar_usuarios_externos function, update the date handling in the row processing
                usuarios_externos.append({
                    'runUsuarioExterno': row.runUsuarioExterno,
                    'dvUsuarioExterno': row.dvUsuarioExterno,
                    'nombres': row.nombres,
                    'apellidoPaterno': row.apellidoParterno,  # Note: matches SP column name
                    'apellidoMaterno': row.apellidoMaterno,
                    'correoElectronico': row.correoElectronico,
                    'codigoPerfilExterno': row.codigoPerfilExterno,
                    'rutEntidad': row.rutEntidad,
                    'numeroTelefono': row.numeroTelefono,
                    'estadoUsuarioExterno': row.estadoUsuarioExterno,
                    'numeroCelular': row.numeroCelular,
                    'fechaCreacion': row.fechaCreacion.isoformat() if hasattr(row.fechaCreacion, 'isoformat') else row.fechaCreacion,
                    'fechaModificacion': row.fechaModificacion.isoformat() if hasattr(row.fechaModificacion, 'isoformat') else row.fechaModificacion,
                    'codigoUsuarioCreacion': row.codigoUsuarioCreacion,
                    'codigoUsuarioModificacion': row.codigoUsuarioModificacion
                })

            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno,
                'usuariosExternos': usuarios_externos
            })
        else:
            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno if iPRMCodigoRetorno == 0 else 'No se encontraron usuarios externos.',
                'usuariosExternos': []
            })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al listar usuarios externos: {str(e)}'
        })

# metodo para crear usuario externo
@usuariosExternos_bp.route('/crearUsuarioExterno', methods=['POST'])
def crear_usuarioExterno():
    datos = request.get_json()
    iRunUsuarioExterno = datos.get('RunUsuarioExterno')
    cDvUsuarioExterno = datos.get('cDvUsuarioExterno')
    vcCorreoElectronico = datos.get('correoElectronico')
    vcCodigoPerfilExterno = datos.get('codigoPerfilExterno')
    iRutEntidad = datos.get('rutEntidad')
    nNumeroTelfono = datos.get('numeroTelefono')
    nNumeroCelular = datos.get('numeroCelular')
    cEstadoUsuarioExterno = datos.get('estadoUsuarioExterno')
    dFechaCreacion = datos.get('fechaCreacion')
    dFechaModificacion = datos.get('fechaModificacion')
    vcCodigoUsuarioCreacion = datos.get('codigoUsuarioCreacion')
    vcCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')
    vcNombres = datos.get('nombre')
    vcApellidoPaterno = datos.get('apellidoPaterno')
    vcApellidoMaterno = datos.get('apellidoMaterno')
   
    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMCreaUsuarioexternoV2] 
                @iCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @iRunUsuarioExterno = ?,
                @cDvUsuarioExterno = ?,
                @vcCorreoElectronico = ?,
                @vcCodigoPerfilExterno = ?,
                @iRutEntidad = ?,
                @nNumeroTelefono = ?,
                @nNumeroCelular = ?,
                @cEstadoUsuarioExterno = ?,
                @dFechaCreacion = ?,
                @dFechaModificacion = ?,
                @vcCodigoUsuarioCreacion = ?,
                @vcCodigoUsuarioModificacion = ?,
                @vcNombres = ?,
                @vcApellidoPaterno = ?,
                @vcApellidoMaterno = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """

        cursor.execute(sql, 
                       iRunUsuarioExterno,
                       cDvUsuarioExterno,
                       vcCorreoElectronico,
                       vcCodigoPerfilExterno,
                       iRutEntidad,
                       nNumeroTelfono,
                       nNumeroCelular,
                       cEstadoUsuarioExterno,
                       dFechaCreacion,
                       dFechaModificacion,
                       vcCodigoUsuarioCreacion,
                       vcCodigoUsuarioModificacion,
                       vcNombres,
                       vcApellidoPaterno,
                       vcApellidoMaterno)
        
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
            'glosaRetorno': f'Error al crear el usuario externo: {str(e)}'
        })

############################################################################
# Método para actualizar usuario externo
@usuariosExternos_bp.route('/actualizarUsuarioExterno', methods=['PUT'])
def actualizar_usuario_externo():
    datos = request.get_json()
    iRunUsuarioExterno = datos.get('runUsuarioExterno')
    vcCorreoElectronico = datos.get('correoElectronico')
    vcCodigoPerfilExterno = datos.get('codigoPerfilExterno')
    iRutEntidad = datos.get('rutEntidad')
    nNumeroTelefono = datos.get('numeroTelefono')
    nNumeroCelular = datos.get('numeroCelular')
    cEstadoUsuarioExterno = datos.get('estadoUsuarioExterno')
    dFechaModificacion = datos.get('fechaModificacion')
    vcCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')
    vcNombres = datos.get('nombres')
    vcApellidoPaterno = datos.get('apellidoPaterno')
    vcApellidoMaterno = datos.get('apellidoMaterno')
   
    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMActualizaUsuarioExternoV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT,
                @vcCorreoElectronico = ?,
                @vcCodigoPerfilExterno = ?,
                @iRutEntidad = ?,
                @nNumeroTelefono = ?,
                @nNumeroCelular = ?,
                @cEstadoUsuarioExterno = ?,
                @dFechaModificacion = ?,
                @vcCodigoUsuarioModificacion = ?,
                @vcNombres = ?,
                @vcApellidoPaterno = ?,
                @vcApellidoMaterno = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """

        cursor.execute(sql, 
                       vcCorreoElectronico,
                       vcCodigoPerfilExterno,
                       iRutEntidad,
                       nNumeroTelefono,
                       nNumeroCelular,
                       cEstadoUsuarioExterno,
                       dFechaModificacion,
                       vcCodigoUsuarioModificacion,
                       vcNombres,
                       vcApellidoPaterno,
                       vcApellidoMaterno)
        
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
            'glosaRetorno': f'Error al actualizar el usuario externo: {str(e)}'
        })

if __name__ == '__main__':
    usuariosExternos_bp.run(debug=True)