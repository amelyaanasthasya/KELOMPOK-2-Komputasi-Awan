#!/bin/bash

set -euo pipefail

LOG_FILE="/opt/provision/provision.log"
SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM baru menyala"

# Membuat folder sumber dan tujuan backup
mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"

# Membuat file contoh jika folder sumber masih kosong
if [ -z "$(ls -A "$SOURCE_DIR")" ]; then
    echo "Data penting perusahaan" > "$SOURCE_DIR/data-perusahaan.txt"
fi

# Membuat script untuk proses backup
cat > /opt/provision/backup.sh <<'EOF'
#!/bin/bash

SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"
LOG_FILE="/opt/provision/provision.log"

DEST_DIR="$BACKUP_DIR/backup-$(date +%Y%m%d-%H%M%S)"

mkdir -p "$DEST_DIR"
rsync -av "$SOURCE_DIR/" "$DEST_DIR/" >> "$LOG_FILE" 2>&1

echo "$(date '+%Y-%m-%d %H:%M:%S') - Backup berhasil ke $DEST_DIR" >> "$LOG_FILE"
EOF

chmod +x /opt/provision/backup.sh

# Menjadwalkan backup setiap satu menit
echo "* * * * * root /opt/provision/backup.sh" > /etc/cron.d/backup-job
chmod 0644 /etc/cron.d/backup-job

# Mengaktifkan layanan cron
service cron start

log "Backup otomatis berhasil dijadwalkan setiap 1 menit"
log "Provisioning selesai"

# Menjaga container tetap berjalan
tail -f /dev/null