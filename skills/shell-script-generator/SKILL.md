---
name: shell-script-generator
description: Create robust shell scripts for automation. Use when the user needs bash scripts for deployment, backup, monitoring, or system administration.
---

# Shell Script Generator

Create reliable, portable shell scripts.

## Script Template

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

# Script description
# Usage: ./script.sh [options] <argument>

# Constants
readonly SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly SCRIPT_NAME="$(basename "${BASH_SOURCE[0]}")"

# Default values
VERBOSE=false
DRY_RUN=false

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
log_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1" >&2
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1" >&2
}

usage() {
    cat <<EOF
Usage: $SCRIPT_NAME [options] <argument>

Options:
    -h, --help      Show this help message
    -v, --verbose   Enable verbose output
    -n, --dry-run   Show what would be done
EOF
}

cleanup() {
    # Cleanup code here
    log_info "Cleaning up..."
}

trap cleanup EXIT

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            usage
            exit 0
            ;;
        -v|--verbose)
            VERBOSE=true
            shift
            ;;
        -n|--dry-run)
            DRY_RUN=true
            shift
            ;;
        *)
            ARGUMENT="$1"
            shift
            ;;
    esac
done

# Main logic
main() {
    log_info "Starting script..."

    if [[ "$DRY_RUN" == true ]]; then
        log_warn "Dry run mode - no changes will be made"
    fi

    # Your code here
}

main "$@"
```

## Deployment Script

```bash
#!/usr/bin/env bash
set -euo pipefail

APP_NAME="myapp"
DEPLOY_DIR="/var/www/$APP_NAME"
BACKUP_DIR="/var/backups/$APP_NAME"

deploy() {
    log_info "Deploying $APP_NAME..."

    # Backup current version
    if [[ -d "$DEPLOY_DIR" ]]; then
        cp -r "$DEPLOY_DIR" "$BACKUP_DIR/$(date +%Y%m%d_%H%M%S)"
    fi

    # Pull latest code
    cd "$DEPLOY_DIR"
    git pull origin main

    # Install dependencies
    npm ci --production

    # Restart service
    sudo systemctl restart "$APP_NAME"

    log_info "Deployment complete!"
}

deploy
```

## Best Practices

| Practice | Description |
|----------|-------------|
| set -euo pipefail | Exit on error, undefined vars |
| Shellcheck | Static analysis |
| Trap cleanup | Handle interrupts |
| Quote variables | Prevent word splitting |
