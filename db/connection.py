import pyodbc

class DatabaseConnection:
    def __init__(self):
        self.conn = None

    def connect(self):
        # Establecer la conexión a la base de datos
        if self.conn is None:
            self.conn = pyodbc.connect(
                r'DRIVER={SQL Server};'
                r'SERVER=10.88.3.133;'  # Reemplaza con tu servidor
                r'DATABASE=dbAdministracion;'  # Reemplaza con tu base de datos
                r'UID=cfuentes;'  # Reemplaza con tu usuario
                r'PWD=Ipscf2019.;'  # Reemplaza con tu contraseña
            )
        return self.conn

    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None

# Instanciamos la clase para usarla globalmente
db_connection = DatabaseConnection()
