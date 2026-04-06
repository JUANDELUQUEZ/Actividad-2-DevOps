# Fecha: 05/04/2026 01:03 am
# Script para gestionar instancias EC2 en AWS con Python y boto3.
# Conecta a AWS para listar o iniciar/detener instancias.
# Desarrollado para la actividad de DevOps.

import boto3
from botocore.exceptions import ClientError

# Importamos boto3 para AWS y ClientError para errores.
# Boto3 usa credenciales del Paso 2 (AWS CLI).
# Región: us-east-1 por defecto.
ec2 = boto3.client('ec2', region_name='us-east-1')

def listar_instancias():
    # Función para listar instancias EC2 en la región.
    # Útil para verificar estados antes de operaciones.
    print("--- Listando Instancias ---")
    try:
        # Llama a describe_instances para obtener todas las instancias.
        response = ec2.describe_instances()
        instancias_encontradas = False
        # Recorre reservas e instancias, imprime ID y estado.
        for reservation in response['Reservations']:
            for instance in reservation['Instances']:
                instancias_encontradas = True
                print(f"ID: {instance['InstanceId']}, Estado: {instance['State']['Name']}")
        
        # Si no hay instancias, informa.
        if not instancias_encontradas:
            print("No se encontraron instancias en esta región.")
            
    except ClientError as e:
        # Maneja errores de AWS.
        print(f"Error crítico al listar instancias: {e}")

def gestionar_instancia(instancia_id, accion):
    # Función para iniciar o detener una instancia específica.
    # Verifica estado actual para evitar operaciones inválidas.
    print(f"\n--- Solicitud para {accion} la instancia {instancia_id} ---")
    try:
        # Describe la instancia para obtener estado.
        response = ec2.describe_instances(InstanceIds=[instancia_id])
        estado_actual = response['Reservations'][0]['Instances'][0]['State']['Name']

        if accion == "iniciar":
            # Si stopped, inicia.
            if estado_actual == "stopped":
                ec2.start_instances(InstanceIds=[instancia_id])
                print(f"Éxito: La instancia {instancia_id} está iniciando.")
            else:
                print(f"Operación denegada: No se puede iniciar porque el estado actual es '{estado_actual}'.")
                
        elif accion == "detener":
            # Si running, detiene.
            if estado_actual == "running":
                ec2.stop_instances(InstanceIds=[instancia_id])
                print(f"Éxito: La instancia {instancia_id} se está deteniendo.")
            else:
                print(f"Operación denegada: No se puede detener porque el estado actual es '{estado_actual}'.")
        else:
            # Acción no reconocida.
            print(f"Error: Acción '{accion}' no reconocida. Usa 'iniciar' o 'detener'.")

    except ClientError as e:
        # Error de API de AWS.
        print(f"Error de API de AWS al procesar la instancia: {e.response['Error']['Message']}")
    except IndexError:
        # ID inexistente.
        print(f"Error: No existe ninguna instancia con el ID {instancia_id} en tu cuenta/región.")

if __name__ == "__main__":
    # Bloque principal: ejecuta si se corre directamente.
    # Lista instancias para verificar conexión.
    #listar_instancias()
    
    # Líneas comentadas para pruebas de iniciar/detener.
    #gestionar_instancia("i-08b30b6875ddd8caa", "iniciar")
    gestionar_instancia("i-08b30b6875ddd8caa", "detener")
