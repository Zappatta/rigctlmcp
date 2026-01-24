#!/usr/bin/env python3
"""
Test audio recording via rigctl.
"""

import time
from rigctl_client import RigctlClient


def test_recording():
    """Test audio recording start/stop."""

    print("Testing audio recording...")
    print("=" * 60)

    host = "host.docker.internal"  # For Docker
    # host = "localhost"  # For local
    port = 4532

    client = RigctlClient(host=host, port=port)

    if not client.connect():
        print("❌ Failed to connect to rigctl")
        return False

    print(f"✓ Connected to {host}:{port}")

    try:
        # Tune to a station
        print("\nTuning to 88.0 FM...")
        client.set_frequency(88_000_000)
        client.set_mode("WFM", 200000)
        print("✓ Tuned")

        freq = client.get_frequency()
        if freq:
            print(f"   Current: {freq/1e6:.3f} MHz")

        # Start recording
        print("\nStarting recording...")
        if not client.start_recording():
            print("❌ Failed to start recording")
            return False

        print("✓ Recording started")

        # Record for 5 seconds
        duration = 5
        print(f"\nRecording for {duration} seconds...")
        for i in range(duration, 0, -1):
            print(f"   {i}...", end="\r", flush=True)
            time.sleep(1)
        print("   Done!     ")

        # Stop recording
        print("\nStopping recording...")
        if not client.stop_recording():
            print("❌ Failed to stop recording")
            return False

        print("✓ Recording stopped")

        print("\n" + "=" * 60)
        print("✓ Recording test completed")
        print("=" * 60)
        print("\nCheck the application's recording directory for the audio file")

        return True

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        client.disconnect()


if __name__ == "__main__":
    success = test_recording()
    exit(0 if success else 1)
