# Makefile for wifi-locker installation

# Installation directories
BINDIR = /usr/local/bin
SYSTEMD_DIR = /etc/systemd/system

# Python scripts (without .py extension when installed)
PYTHON_SCRIPTS = wifi-locker-pre.py wifi-locker-post.py
INSTALLED_BINS = $(BINDIR)/wifi-locker-pre $(BINDIR)/wifi-locker-post

# Systemd files
SERVICE_FILES = wifi-locker-pre.service wifi-locker-post.service
TIMER_FILES = wifi-locker-pre.timer

.PHONY: install uninstall

install:
	@echo "Installing Python scripts to $(BINDIR)..."
	install -D -m 755 wifi-locker-pre.py $(BINDIR)/wifi-locker-pre
	install -D -m 755 wifi-locker-post.py $(BINDIR)/wifi-locker-post
	@echo "Installing systemd service files to $(SYSTEMD_DIR)..."
	install -D -m 644 wifi-locker-pre.service $(SYSTEMD_DIR)/wifi-locker-pre.service
	install -D -m 644 wifi-locker-post.service $(SYSTEMD_DIR)/wifi-locker-post.service
	install -D -m 644 wifi-locker-pre.timer $(SYSTEMD_DIR)/wifi-locker-pre.timer
	@echo "Reloading systemd daemon and enabling services..."
	systemctl daemon-reload
	systemctl enable --now wifi-locker-pre.timer
	systemctl enable wifi-locker-post
	@echo "Done"

uninstall:
	@echo "Disabling services..."
	systemctl enable --now wifi-locker-pre.timer
	systemctl enable wifi-locker-post
	@echo "Removing Python scripts from $(BINDIR)..."
	rm -f $(BINDIR)/wifi-locker-pre $(BINDIR)/wifi-locker-post
	@echo "Removing systemd files from $(SYSTEMD_DIR)..."
	rm -f $(SYSTEMD_DIR)/wifi-locker-pre.service
	rm -f $(SYSTEMD_DIR)/wifi-locker-post.service
	rm -f $(SYSTEMD_DIR)/wifi-locker-pre.timer
	@echo "Reloading systemd daemon..."
	systemctl daemon-reload
	@echo "Done"
