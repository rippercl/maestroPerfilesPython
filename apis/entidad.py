from flask import Blueprint, request, jsonify
from db.connection import db_connection  # Importamos la conexión de db.py

entidad_bp = Blueprint('entidad', __name__)

##########################################################################
# Método para crear entidad
@entidad_bp.route('/crearEntidad', methods=['POST'])
def crear_entidad():
    datos = request.get_json()
    iRutEntidad = datos.get('rutEntidad')
    cDvEntidad = datos.get('dvEntidad')
    vcRazonSocial = datos.get('razonSocial')
    vcNombreEntidad = datos.get('nombreEntidad')
    vcCodigoEntidad = datos.get('codigoEntidad')
    iCodigoEntidadCore = datos.get('codigoEntidadCore')
    iCodigoEntidadSafem = datos.get('codigoEntidadSafem')
    iCodigoTipoEntidad = datos.get('codigoTipoEntidad')
    cVigenciaEntidad = datos.get('vigenciaEntidad')
    dFechaCreacion = datos.get('fechaCreacion')
    dFechaActualizacion = datos.get('fechaActualizacion')
    vcCodigoUsuarioCreacion = datos.get('codigoUsuarioCreacion')
    vcCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')
   
    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMCreaEntidadV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT,
                @iRUTEntidad = ?,
                @cDVEntidad = ?,
                @vcRazonSocial = ?,
                @vcNombreEntidad = ?,
                @vcCodigoEntidad = ?,
                @iCodigoEntidadCore = ?,
                @iCodigoEntidadSafem = ?,
                @iCodigoTipoEntidad = ?,
                @cVigenciaEntidad = ?,
                @dFechaCreacion = ?,
                @dFechaActualizacion = ?,
                @vcCodigoUsuarioCreacion = ?,
                @vcCodigoUsuarioModificacion = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """

        cursor.execute(sql, 
                       iRutEntidad,
                       cDvEntidad,
                       vcRazonSocial,
                       vcNombreEntidad,
                       vcCodigoEntidad,
                       iCodigoEntidadCore,
                       iCodigoEntidadSafem,
                       iCodigoTipoEntidad,
                       cVigenciaEntidad,
                       dFechaCreacion,
                       dFechaActualizacion,
                       vcCodigoUsuarioCreacion,
                       vcCodigoUsuarioModificacion)
        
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
            'glosaRetorno': f'Error al crear la entidad: {str(e)}'
        })

##############################################################################
# Método para actualizar entidad
@entidad_bp.route('/actualizarEntidad', methods=['PUT'])
def actualizar_entidad():
    datos = request.get_json()
    iPRMRutEntidad = datos.get('rutEntidad')
    vcPRMRazonSocialEntidad = datos.get('razonSocialEntidad')
    vcPRMNombreEntidad = datos.get('nombreEntidad')
    vcPRMCodigoEntidad = datos.get('codigoEntidad')
    iPRMCodigoTipoEntidad = datos.get('codigoTipoEntidad')
    iPRMCodigoEntidadCORE = datos.get('codigoEntidadCORE')
    iPRMCodigoEntidadSafem = datos.get('codigoEntidadSafem')
    cPRMVigenciaEntidad = datos.get('vigenciaEntidad')
    vcPRMCodigoUsuarioActualizacion = datos.get('codigoUsuarioActualizacion')
   
    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMActualizaEntidad] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT,
                @iPRMRutEntidad = ?,
                @vcPRMRazonSocialEntidad = ?,
                @vcPRMNombreEntidad = ?,
                @vcPRMCodigoEntidad = ?,
                @iPRMCodigoTipoEntidad = ?,
                @iPRMCodigoEntidadCORE = ?,
                @iPRMCodigoEntidadSafem = ?,
                @cPRMVigenciaEntidad = ?,
                @vcPRMCodigoUsuarioActualizacion = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """

        cursor.execute(sql, 
                       iPRMRutEntidad,
                       vcPRMRazonSocialEntidad,
                       vcPRMNombreEntidad,
                       vcPRMCodigoEntidad,
                       iPRMCodigoTipoEntidad,
                       iPRMCodigoEntidadCORE,
                       iPRMCodigoEntidadSafem,
                       cPRMVigenciaEntidad,
                       vcPRMCodigoUsuarioActualizacion)
        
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
            'glosaRetorno': f'Error al actualizar la entidad: {str(e)}'
        })

if __name__ == '__main__':
    aplicaciones_bp.run(debug=True)