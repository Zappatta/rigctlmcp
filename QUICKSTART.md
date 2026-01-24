# Rigctl MCP - Quick Start Guide

Get started with rigctl MCP in 5 minutes.

## Prerequisites

- Python 3.10+
- SDR++ (or other rigctl-compatible software)
- SDR hardware connected and working

## Step 1: Install

```bash
cd rigctl-mcp
pip install -e .
```

## Step 2: Configure SDR++

1. Open SDR++
2. Module Manager → Enable **Rigctl Server**
3. Rigctl settings:
   - Port: **4532**
   - Bind: **0.0.0.0** (if using Docker) or **127.0.0.1** (local)
4. Connect your SDR

## Step 3: Test Connection

```bash
python scripts/tests/test_rigctl.py
```

You should see:
```
✓ Connected
✓ Current frequency: XXX.XXX MHz
✓ Set frequency
✓ Verified: 100.000 MHz
```

## Step 4: Try FM Tuning

```bash
python scripts/tests/test_fm.py
```

Tunes through several FM stations.

## Step 5: Test Recording

```bash
python scripts/tests/test_recording.py
```

Records 5 seconds of audio.

## Step 6: Use with a Desktop Client

Add to your MCP client configuration:

```json
{
  "mcpServers": {
    "rigctl": {
      "command": "python",
      "args": ["/absolute/path/to/rigctl-mcp/server.py"]
    }
  }
}
```

Restart your desktop client.

## Step 7: Try it!

Try these prompts:

- "Tune to 88.5 FM"
- "What frequency are we on?"
- "Record 30 seconds at 101.1 FM"
- "Switch to 148 MHz and set USB mode"

## Troubleshooting

### Connection Refused

**Problem**: Test fails with "Connection refused"

**Fix**:
```bash
# Check if rigctl is listening
ss -tln | grep 4532

# If not, check SDR++ Module Manager
# Make sure Rigctl Server is enabled and running
```

### Wrong Host

**In Docker?** Use `host.docker.internal`

**Local?** Use `localhost`

Edit test scripts to match your setup.

### Port Already in Use

**Problem**: Port 4532 already used

**Fix**: Change port in SDR++ settings and in connection calls.

## Next Steps

- Read full [README.md](README.md) for all available tools
- Check [server.py](server.py) to see MCP tool definitions
- Explore [rigctl_client.py](rigctl_client.py) for protocol details

## Common Commands

### Tune to FM Station
```python
connect("host.docker.internal", 4532)
tune_fm_station(88.5)
```

### Record Audio
```python
connect("localhost", 4532)
record_audio(
    frequency_hz=101100000,
    mode="WFM",
    duration_seconds=60
)
```

### Manual Control
```python
connect("localhost", 4532)
set_frequency(148000000)  # 148 MHz
set_mode("USB", 2400)     # USB mode, 2.4kHz
start_recording()
# ...
stop_recording()
```

## That's It!

You now have full SDR control via MCP. Happy listening! 📻
