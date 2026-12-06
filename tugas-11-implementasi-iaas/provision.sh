
#!/bin/bash
# Tugas 11 - Implementasi IaaS
# Skenario: Backup Otomatis Terjadwal

set -euo pipefail

LOG_FILE="/opt/provision/provision.log"

# Fungsi mencatat aktivitas
log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM baru menyala"

# ==========================================
# 1. KONFIGURASI DIREKTORI BACKUP
# ==========================================

SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"

# Membuat direktori jika belum tersedia
mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"

log "Direktori sumber dan backup berhasil disiapkan"

# ==========================================
# 2. MEMBUAT SCRIPT BACKUP
# ==========================================

cat > /opt/provision/backup.sh <<'EOF'
#!/bin/bash

SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"
LOG_FILE="/opt/provision/backup.log"

# Membuat nama folder berdasarkan tanggal dan waktu
BACKUP_FOLDER="$BACKUP_DIR/backup-$(date '+%Y%m%d-%H%M%S')"

mkdir -p "$BACKUP_FOLDER"

echo "$(date '+%Y-%m-%d %H:%M:%S') - Backup dimulai" >> "$LOG_FILE"

# Menyalin data menggunakan rsync
rsync -av "$SOURCE_DIR/" "$BACKUP_FOLDER/" >> "$LOG_FILE" 2>&1

echo "$(date '+%Y-%m-%d %H:%M:%S') - Backup selesai: $BACKUP_FOLDER" >> "$LOG_FILE"
EOF

chmod +x /opt/provision/backup.sh

log "Script backup berhasil dibuat"

# ==========================================
# 3. MENJADWALKAN BACKUP MENGGUNAKAN CRON
# ==========================================

# Backup dilakukan setiap satu menit
echo "* * * * * root /opt/provision/backup.sh" > /etc/cron.d/backup-job

chmod 0644 /etc/cron.d/backup-job

log "Jadwal backup berhasil dibuat (setiap 1 menit)"

# ==========================================
# 4. MENJALANKAN CRON
# ==========================================

service cron start

log "Layanan cron berhasil dijalankan"

# ==========================================
# 5. BACKUP PERTAMA SAAT STARTUP
# ==========================================

/opt/provision/backup.sh

log "Backup pertama berhasil dijalankan"
log "Provisioning selesai - otomasi aktif"

# ==========================================
# 6. MENJAGA CONTAINER TETAP HIDUP
# ==========================================

tail -f /dev/null
