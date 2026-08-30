# Vibe sandbox image. Used for executing untrusted skill scripts.
FROM python:3.12-slim

# Create non-root user
RUN useradd --create-home --uid 1000 sandbox
USER sandbox
WORKDIR /home/sandbox

# Restricted entrypoint
COPY --chown=sandbox:sandbox entrypoint.sh /entrypoint.sh
USER root
RUN chmod +x /entrypoint.sh
USER sandbox

ENTRYPOINT ["/entrypoint.sh"]
