# Rostrum corporativo · la imagen (intención 0005, fase 1).
#
# Una sola imagen para la nube de la organización (Azure, AWS, Google Cloud) y para su centro de datos.
# Se construye desde la carpeta del plugin:
#
#   docker build -f despliegue/Dockerfile -t criterio-rostrum:1.9.0 plugins/criterio-server
#
# Los datos de la organización van en el volumen /datos; la imagen no trae ninguno. Criterio no opera ningún
# servidor: la imagen corre donde la organización decide.
ARG BASE=python:3.12-slim
FROM ${BASE}

LABEL org.opencontainers.image.title="Criterio · Rostrum" \
      org.opencontainers.image.description="El gestor de agentes de Criterio, en la infraestructura de la organización" \
      org.opencontainers.image.source="https://github.com/josenanez/criterio"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    CRITERIO_MAPA=/datos/.criterio/rostrum/config.json \
    CRITERIO_PUERTO=8787 \
    CRITERIO_ABIERTO=1

# Un usuario sin privilegios ni shell; el código es de root y no se puede cambiar desde adentro.
RUN useradd --system --uid 10001 --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin rostrum \
    && mkdir -p /datos && chown 10001:10001 /datos
COPY --chown=root:root . /app/criterio-server
WORKDIR /app/criterio-server/scripts
USER 10001

EXPOSE 8787
VOLUME ["/datos"]
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD ["python3", "-c", "import os,sys,urllib.request as u; sys.exit(0 if u.urlopen('http://127.0.0.1:%s/salud' % os.environ.get('CRITERIO_PUERTO', '8787'), timeout=4).status == 200 else 1)"]
ENTRYPOINT ["python3", "servidor.py"]
