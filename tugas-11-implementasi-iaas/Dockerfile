
FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Asia/Jakarta

# Install tools otomasi
RUN apt-get update && apt-get install -y \
    cron \
    rsync \
    curl \
    tzdata \
    nano \
    && rm -rf /var/lib/apt/lists/*

# Direktori kerja
WORKDIR /opt/provision

# Copy script
COPY provision.sh /opt/provision/provision.sh

# Izin eksekusi
RUN chmod +x /opt/provision/provision.sh

# Jalankan script menggunakan Bash
ENTRYPOINT ["/bin/bash", "/opt/provision/provision.sh"]
