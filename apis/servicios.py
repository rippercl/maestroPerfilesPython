from flask import Blueprint, request, jsonify
from db.connection import db_connection  # Importamos la conexión de db.py

servicios_bp = Blueprint('servicios', __name__)

#################################################################################
#listar servicios
@servicios_bp.route('/servicios', methods=['GET'])
def get_servicios():
    tipo_servicio = request.args.get('tipo_servicio', default=None, type=str)

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMListaServiciosV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoTipoServicio = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, tipo_servicio)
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
            servicios = []
            for row in rows:
                servicios.append({
                    'codigoServicio': row.codigoServicio,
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
                'servicios': servicios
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

#################################################################################
# consultar servicio
@servicios_bp.route('/consultarServicio', methods=['GET'])
def consultar_servicio():
    codigo_servicio = request.args.get('codigoServicio', default=None, type=str)
    
    if not codigo_servicio:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': 'El código de servicio es requerido.'
        })

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMConsultaServicioV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoServicio = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, codigo_servicio)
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

        if rows and len(rows) > 0:
            row = rows[0]  # Tomamos el primer resultado
            servicio = {
                'codigoServicio': row.codigoServicio,
                'nombre': row.nombre,
                'descripcion': row.descripcion,
                'estado': row.estado,
                'fechaCreacion': row.fechaCreacion.isoformat() if row.fechaCreacion else None,
                'fechaModificacion': row.fechaModificacion.isoformat() if row.fechaModificacion else None,
                'codigoUsuarioCreacion': row.codigoUsuarioCreacion,
                'codigoUsuarioModificacion': row.codigoUsuarioModificacion,
                'urlServicio': row.vcUrlServicio if hasattr(row, 'vcUrlServicio') else None
            }

            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno,
                'servicio': servicio
            })
        else:
            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno if iPRMCodigoRetorno != 0 else 'No se encontró el servicio.',
                'servicio': None
            })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al consultar el servicio: {str(e)}'
        })

#################################################################################
# crear servicio
@servicios_bp.route('/crearServicio', methods=['POST'])
def crear_servicio():
    datos = request.get_json()
    vcPRMCodigoServicio = datos.get('codigoServicio')
    vcPRMNombre = datos.get('nombre')
    vcPRMDescripcion = datos.get('descripcion')
    cPRMEstado = datos.get('estado')
    vcPRMCodigoUsuarioCreacion = datos.get('codigoUsuarioCreacion')
    vcPRMCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')
    vcPRMUrlServicio = datos.get('urlServicio')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMCreaServicioV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoServicio = ?,
                @vcPRMNombre = ?,
                @vcPRMDescripcion = ?,
                @cPRMEstado = ?,
                @vcPRMCodigoUsuarioCreacion = ?,
                @vcPRMCodigoUsuarioModificacion = ?,
                @vcPRMUrlServicio = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, 
                      vcPRMCodigoServicio, 
                      vcPRMNombre, 
                      vcPRMDescripcion, 
                      cPRMEstado, 
                      vcPRMCodigoUsuarioCreacion,
                      vcPRMCodigoUsuarioModificacion,
                      vcPRMUrlServicio)
        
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
            'glosaRetorno': f'Error al crear el servicio: {str(e)}'
        })

#################################################################################
# actualizar servicio
@servicios_bp.route('/actualizarServicio', methods=['POST'])
def actualizar_servicio():
    datos = request.get_json()
    vcPRMCodigoServicio = datos.get('codigoServicio')
    vcPRMNombre = datos.get('nombre')
    vcPRMDescripcion = datos.get('descripcion')
    cPRMEstado = datos.get('estado')
    vcPRMCodigoUsuarioModificacion = datos.get('codigoUsuarioModificacion')
    vcPRMUrlServicio = datos.get('urlServicio')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMActualizaServicioV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoServicio = ?,
                @vcPRMNombre = ?,
                @vcPRMDescripcion = ?,
                @cPRMEstado = ?,
                @vcPRMCodigoUsuarioModificacion = ?,
                @vcPRMUrlServicio = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, 
                      vcPRMCodigoServicio, 
                      vcPRMNombre, 
                      vcPRMDescripcion, 
                      cPRMEstado, 
                      vcPRMCodigoUsuarioModificacion,
                      vcPRMUrlServicio)
        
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
            'glosaRetorno': f'Error al actualizar el servicio: {str(e)}'
        })

#################################################################################
# eliminar servicio
@servicios_bp.route('/eliminarServicio', methods=['POST'])
def eliminar_servicio():
    datos = request.get_json()
    vcPRMCodigoServicio = datos.get('codigoServicio')

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMEliminaServicioV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoServicio = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, vcPRMCodigoServicio)
        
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
            'glosaRetorno': f'Error al eliminar el servicio: {str(e)}'
        })

if __name__ == '__main__':
    servicios_bp.run(debug=True)