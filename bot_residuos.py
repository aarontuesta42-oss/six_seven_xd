name: Bot Residuos Sólidos

on:
  schedule:
    # Esto le dice a GitHub que lo ejecute cada 30 minutos
    - cron: '*/30 * * * *' 
  workflow_dispatch: # Esto te permite ejecutarlo manualmente con un botón

jobs:
  enviar_respuesta:
    runs-on: ubuntu-latest

    steps:
      - name: Clonar el repositorio
        uses: actions/checkout@v4
        
      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.10'
          
      - name: Instalar dependencias
        run: pip install -r requirements.txt
        
      - name: Ejecutar el bot
        run: python bot_residuos.py
