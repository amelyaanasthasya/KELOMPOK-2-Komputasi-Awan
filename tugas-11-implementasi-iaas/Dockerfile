# Simulasi "VM Linux kustom" - pakai base image OS penuh, BUKAN slim/alpine,
# supaya mendekati pengalaman provisioning VM (banyak tool tersedia).
FROM ubuntu:22.04

# Install tools untuk backup otomatis
RUN apt-get update && apt-get install -y cron rsync curl && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/provision

COPY provision.sh .
RUN chmod +x provision.sh

# Menjalankan provision.sh saat container start
ENTRYPOINT ["./provision.sh"]