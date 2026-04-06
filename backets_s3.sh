#!/bin/bash

# Configuración de variables
BUCKET_NAME="mi-bucket-devops-actividad-2"
DIRECTORIO_ORIGEN="/c/dev/Universidad/DevOps/Actividad-2-DevOps"
# Se agrega la hora al nombre para no sobrescribir respaldos del mismo día
BACKUP_FILE="backup_$(date +%F_%H-%M-%S).tar.gz"
LOG_FILE="backup.log"

echo "=== Iniciando proceso de respaldo: $(date) ===" >> $LOG_FILE

# 1. Validación de existencia del directorio
if [ ! -d "$DIRECTORIO_ORIGEN" ]; then
    echo "ERROR: El directorio de origen $DIRECTORIO_ORIGEN no existe. Abortando." | tee -a $LOG_FILE
    exit 1
fi

echo "Comprimiendo el directorio $DIRECTORIO_ORIGEN..." >> $LOG_FILE

# 2. Compresión con validación de éxito
if tar -czf $BACKUP_FILE $DIRECTORIO_ORIGEN >> $LOG_FILE 2>&1; then
    echo "Compresión exitosa: $BACKUP_FILE" >> $LOG_FILE
else
    echo "ERROR: Falló la compresión del directorio." | tee -a $LOG_FILE
    exit 1
fi

echo "Subiendo a S3 ($BUCKET_NAME)..." >> $LOG_FILE

# 3. Subida a S3 con validación
if aws s3 cp $BACKUP_FILE s3://$BUCKET_NAME/ >> $LOG_FILE 2>&1; then
    echo "Respaldo subido exitosamente a s3://$BUCKET_NAME/" | tee -a $LOG_FILE
else
    echo "ERROR: Falló la subida del respaldo a S3. Verifica tus credenciales o conexión." | tee -a $LOG_FILE
    exit 1
fi

echo "=== Proceso finalizado exitosamente ===" >> $LOG_FILE