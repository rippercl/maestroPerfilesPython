from flask import Blueprint, request, jsonify
from db.connection import db_connection  # Importamos la conexión de db.py

aplicaciones_bp = Blueprint('aplicaciones', __name__)

###################################################################################
# consulta aplicacion
###################################################################################
# consultar aplicacion por codigo
@aplicaciones_bp.route('/consultarAplicacion', methods=['GET'])
def consultar_aplicacion():
    codigo_aplicacion = request.args.get('codigoAplicacion', default=None, type=str)
    
    if not codigo_aplicacion:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': 'El código de aplicación es requerido.'
        })

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMConsultaAplicacionV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoAplicacion = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
       
        cursor.execute(sql, codigo_aplicacion)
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

        # Verificar si el código de retorno indica que la aplicación no existe
        if iPRMCodigoRetorno == -1 and "no existe" in vcPRMGlosaRetorno.lower():
            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': f'La aplicación con código {codigo_aplicacion} no existe en la base de datos.',
                'aplicacion': None
            })

        if rows and len(rows) > 0:
            row = rows[0]  # Tomamos el primer resultado
            aplicacion = {
                'codigoAplicacion': row.codigoAplicacion,
                'nombre': row.nombre,
                'descripcion': row.descripcion
            }

            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno,
                'aplicacion': aplicacion
            })
        else:
            return jsonify({
                'codigoRetorno': iPRMCodigoRetorno,
                'glosaRetorno': vcPRMGlosaRetorno if iPRMCodigoRetorno != 0 else 'No se encontró la aplicación.',
                'aplicacion': None
            })

    except Exception as e:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': f'Error al consultar la aplicación: {str(e)}'
        })

############################################################################################
# metodo para actualizar aplicacion
@aplicaciones_bp.route('/actualizarAplicacion', methods=['PUT'])
def actualizar_aplicacion():
    datos = request.get_json()
    vcPRMCodigoAplicacion = datos.get('codigoAplicacion')
    vcPRMNombre = datos.get('nombre')
    vcPRMDescripcion = datos.get('descripcion')
    
    if not vcPRMCodigoAplicacion or not vcPRMNombre:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': 'El código de aplicación y el nombre son requeridos.'
        })

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMActualizaAplicacionV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoAplicacion = ?,
                @vcPRMNombre = ?,
                @vcPRMDescripcion = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, 
                      vcPRMCodigoAplicacion, 
                      vcPRMNombre, 
                      vcPRMDescripcion)
        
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
            'glosaRetorno': f'Error al actualizar la aplicación: {str(e)}'
        })

######################################################################################
# metodo para eliminar aplicacion
@aplicaciones_bp.route('/eliminarAplicacion', methods=['DELETE'])
def eliminar_aplicacion():
    datos = request.get_json()
    vcPRMCodigoAplicacion = datos.get('codigoAplicacion')
    
    if not vcPRMCodigoAplicacion:
        return jsonify({
            'codigoRetorno': -1,
            'glosaRetorno': 'El código de aplicación es requerido.'
        })

    try:
        conn = db_connection.connect()  # Usamos la conexión centralizada
        cursor = conn.cursor()

        sql = """
            DECLARE @iPRMCodigoRetorno int,
                    @vcPRMGlosaRetorno varchar(512)
            
            EXEC [dbo].[spADMEliminaAplicacionV2] 
                @iPRMCodigoRetorno = @iPRMCodigoRetorno OUTPUT, 
                @vcPRMGlosaRetorno = @vcPRMGlosaRetorno OUTPUT, 
                @vcPRMCodigoAplicacion = ?
                
            SELECT  @iPRMCodigoRetorno as 'iPRMCodigoRetorno',
                    @vcPRMGlosaRetorno as 'vcPRMGlosaRetorno'
        """
        
        cursor.execute(sql, vcPRMCodigoAplicacion)
        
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
            'glosaRetorno': f'Error al eliminar la aplicación: {str(e)}'
        })


if __name__ == '__main__':
    aplicaciones_bp.run(debug=True)