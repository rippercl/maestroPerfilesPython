from flask import Blueprint, request, jsonify
from db.connection import db_connection  # Importamos la conexión de db.py

perfiles_bp = Blueprint('perfiles', __name__)
# Lista perfiles
@perfiles_bp.route('/perfiles', methods=['GET'])
def get_servicios():
    tipo_perfil = request.args.get('tipo_perfil', default=None, type=str)

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMListaPerfilesV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoTipoPerfil = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, tipo_perfil)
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
            perfiles = []
            for row in rows:
                perfiles.append({
                    'codigoAplicacion': row.codigoAplicacion,
                    'codigoPerfil': row.codigoPerfil,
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
                'servicios': perfiles
            })

        else:
            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno if iPRMCodigoRetorno != 0 else 'No se encontraron servicios.',
                'servicios': []
            })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al consultar la base de datos: {str(e)}'
        })

###########################################################################
# metodo crea perfil
@perfiles_bp.route('/crearPerfil', methods=['POST'])
def crear_perfil():
    datos = request.get_json()
    vcPRMCodigoAplicacion = datos.get('codigoAplicacion')
    vcPRMCodigoPerfil = datos.get('codigoPerfil')
    vcPRMNombre = datos.get('nombre')
    vcPRMDescripcion = datos.get('descripcion')
    cPRMEstado = datos.get('estado')
    vcPRMCodigoUsuarioCreacion = datos.get('codigoUsuarioCreacion')
    vcPRMCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMCreaPerfilV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoAplicacion = ?, 
                @vcPRMCodigoPerfil = ?, 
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
                       vcPRMCodigoPerfil, 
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
            'glosaRetorno': f'Error al ejecutar el procedimiento almacenado: {str(e)}'
        })


###########################################################################
# metodo actualiza perfil

@perfiles_bp.route('/actualizarPerfil', methods=['POST'])
def actualizar_perfil():
    datos = request.get_json()
    vcPRMCodigoAplicacion = datos.get('codigoAplicacion')
    vcPRMCodigoPerfil = datos.get('codigoPerfil')
    vcPRMNombre = datos.get('nombre')
    vcPRMDescripcion = datos.get('descripcion')
    cPRMEstado = datos.get('estado')
    vcPRMCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @return_value int,
                    @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC    @return_value = [dbo].[spADMActualizaPerfilV2]
                    @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT,
                    @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT,
                    @vcPRMCodigoAplicacion = ?,
                    @vcPRMCodigoPerfil = ?,
                    @vcPRMNombre = ?,
                    @vcPRMDescripcion = ?,
                    @cPRMEstado = ?,
                    @vcPRMCodigoUsuarioModificacion = ?

            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """

        cursor.execute(sql, 
                       vcPRMCodigoAplicacion, 
                       vcPRMCodigoPerfil, 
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
            'glosaRetorno': f'Error al ejecutar el procedimiento almacenado: {str(e)}'
        })

#######################################################################
# metodo para eliminar perfil
@perfiles_bp.route('/eliminarPerfil', methods=['POST'])
def eliminar_perfil():
    datos = request.get_json()
    vcPRMCodigoAplicacion = datos.get('codigoAplicacion')
    vcPRMCodigoPerfil = datos.get('codigoPerfil')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada (corregido el método)
        cursor = conn.cursor()

        sql = """
            DECLARE @return_value int,
                    @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)

            EXEC    @return_value = [dbo].[spADMEliminaPerfilV2]
                    @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT,
                    @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT,
                    @vcPRMCodigoAplicacion = ?,
                    @vcPRMCodigoPerfil = ?

            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """

        cursor.execute(sql, vcPRMCodigoAplicacion, vcPRMCodigoPerfil)
        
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
            'glosaRetorno': f'Error al ejecutar el procedimiento almacenado: {str(e)}'
        })

####################################################################### 
# metodo para consultar perfil
@perfiles_bp.route('/consultarPerfil', methods=['GET'])
def consultar_perfil():
    vcPRMCodigoAplicacion = request.args.get('codigoAplicacion', default=None, type=str)
    vcPRMCodigoPerfil = request.args.get('codigoPerfil', default=None, type=str)

    if not vcPRMCodigoAplicacion or not vcPRMCodigoPerfil:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': 'Los parámetros codigoAplicacion y codigoPerfil son obligatorios.'
        })

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)

            EXEC [dbo].[spADMConsultaPerfilV2]
                    @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT,
                    @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT,
                    @vcPRMCodigoAplicacion = ?,
                    @vcPRMCodigoPerfil = ?

            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """

        cursor.execute(sql, vcPRMCodigoAplicacion, vcPRMCodigoPerfil)
        
        # Obtener los resultados del perfil
        perfil_data = cursor.fetchone()
        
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
        
        if perfil_data:
            perfil = {
                'codigoAplicacion': perfil_data.codigoAplicacion,
                'codigoPerfil': perfil_data.codigoPerfil,
                'nombre': perfil_data.nombre,
                'descripcion': perfil_data.descripcion,
                'estado': perfil_data.estado,
                'fechaCreacion': perfil_data.fechaCreacion.isoformat() if perfil_data.fechaCreacion else None,
                'fechaModificacion': perfil_data.fechaModificacion.isoformat() if perfil_data.fechaModificacion else None,
                'codigoUsuarioCreacion': perfil_data.codigoUsuarioCreacion,
                'codigoUsuarioModificacion': perfil_data.codigoUsuarioModificacion
            }
            
            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno,
                'perfil': perfil
            })
        else:
            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno,
                'perfil': None
            })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al consultar el perfil: {str(e)}',
            'perfil': None
        })

if __name__ == '__main__':
    perfiles_bp.run(debug=True)