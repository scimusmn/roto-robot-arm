# UFACTORY Robot Configuration

[`850_configs.tar.gz`](850_configs.tar.gz) contains the tested robot arm's
motion parameters, tooling offsets, payload, I/O settings, and safety boundaries. These settings are specific to the original ROTO robot arm and may need adjustment for different installations if physical size and shape of container changes.

## Original installation

- Model: UFACTORY 850
- Firmware: 2.7.1
- UFACTORY Studio: 2.7.0
- Exported: December 17, 2026

## Import and export

In UFACTORY Studio, open **Settings → General → Advanced Settings**.

- To restore settings, click **Import** and select `850_configs.tar.gz` without extracting it.
- To save changes, click **Export**, replace the archive in this directory, and commit it to Git.

